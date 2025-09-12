import os
import requests
from typing import TypedDict, List, Optional, Literal
from langgraph.graph import StateGraph, END
from langchain_core.messages import HumanMessage, SystemMessage
from utils import create_llm, get_today_str
from seo_extractor import extract_key_metrics, format_metrics_as_text
from dotenv import load_dotenv

load_dotenv()

class SEOAgentState(TypedDict):
    url: str
    raw_pagespeed_data: Optional[dict]
    technical_analysis: Optional[dict]
    content_analysis: Optional[dict]
    recommendations: Optional[List[str]]
    report: Optional[str]
    errors: Optional[List[str]]
    analysis_date: Optional[str]


llm = create_llm()


def validate_url_node(state: SEOAgentState) -> SEOAgentState:
    """Validate and normalize the input URL"""
    url = state["url"]
    
    if not url.startswith(("http://", "https://")):
        url = f"https://{url}"
    
    try:
        response = requests.head(url, timeout=10, allow_redirects=True)
        if response.status_code < 400:
            state["url"] = response.url 
            state["analysis_date"] = get_today_str()
        else:
            state["errors"] = [f"URL returned status code: {response.status_code}"]
    except Exception as e:
        state["errors"] = [f"Failed to validate URL: {str(e)}"]
    
    return state
    
def fetch_pagespeed_node(state: SEOAgentState) -> SEOAgentState:
    """Fetch PageSpeed Insights data"""
    url = state["url"]
    api_key = os.getenv("GOOGLE_PAGESPEED_KEY")
    
    if not api_key:
        state["errors"] = state.get("errors", []) + ["GOOGLE_PAGESPEED_KEY environment variable not found"]
        return state
    
    try:
        # Use the correct API endpoint format
        pagespeed_url = f'https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url={url}&key={api_key}&category=performance&category=seo&category=accessibility&category=best-practices'
        
        response = requests.get(pagespeed_url, timeout=30)
        print(f'Response status: {response.status_code}')
        
        if response.status_code == 200:
            state["raw_pagespeed_data"] = response.json()
        else:
            state["errors"] = state.get("errors", []) + [f"PageSpeed API returned status code: {response.status_code}"]
            
    except Exception as e:
        state["errors"] = state.get("errors", []) + [f"Failed to fetch PageSpeed data: {str(e)}"]
    
    return state
    
def technical_analysis_node(state: SEOAgentState) -> SEOAgentState:
    """Analyze technical SEO aspects using extracted metrics"""
    if not state["raw_pagespeed_data"]:
        state["errors"] = state.get("errors", []) + ["No PageSpeed data available for analysis"]
        return state
    
    try:
        # Extract metrics using existing function
        metrics = extract_key_metrics(state["raw_pagespeed_data"])
        state["technical_analysis"] = metrics
        
    except Exception as e:
        state["errors"] = state.get("errors", []) + [f"Technical analysis failed: {str(e)}"]
    
    return state
    
def content_analysis_node(state: SEOAgentState) -> SEOAgentState:
    """Analyze content aspects using LLM"""
    if not state["technical_analysis"]:
        return state
    
    try:
        # Extract content-related data from technical analysis
        doc_title = state["technical_analysis"].get("document_title", {})
        meta_desc = state["technical_analysis"].get("meta_description", {})
        
        prompt = f"""
        Analyze the following SEO content elements for the website {state["url"]}:
        
        Document Title: {doc_title.get('title', 'Not found') if isinstance(doc_title, dict) else 'Not available'}
        Meta Description: {meta_desc.get('title', 'Not found') if isinstance(meta_desc, dict) else 'Not available'}
        
        Provide analysis on:
        1. Title effectiveness and length
        2. Meta description quality and length
        3. Content optimization suggestions
        4. Keyword optimization opportunities
        
        Return your analysis as a structured summary.
        """
        
        messages = [
            SystemMessage(content="You are a Content SEO Specialist with expertise in analyzing website content for search engine optimization. Focus on title tags, meta descriptions, content quality, and keyword optimization opportunities."),
            HumanMessage(content=prompt)
        ]
        
        response = llm.invoke(messages)
        state["content_analysis"] = {"analysis": response.content}
        
    except Exception as e:
        state["errors"] = state.get("errors", []) + [f"Content analysis failed: {str(e)}"]
    
    return state
    
    
    
def generate_recommendations_node(state: SEOAgentState) -> SEOAgentState:
    """Generate SEO recommendations using LLM"""
    try:
        # Prepare analysis summary for LLM
        technical_summary = ""
        if state["technical_analysis"]:
            scores = {
                "Performance": state["technical_analysis"].get("performance_score", 0),
                "Accessibility": state["technical_analysis"].get("accessibility_score", 0),
                "Best Practices": state["technical_analysis"].get("best_practices_score", 0),
                "SEO": state["technical_analysis"].get("seo_score", 0)
            }
            technical_summary = f"Lighthouse Scores: {scores}"
        
        content_summary = state["content_analysis"].get("analysis", "No content analysis available") if state["content_analysis"] else "No content analysis available"
        
        
        prompt = f"""
        Based on the SEO analysis for {state["url"]}:
        
        Technical Analysis: {technical_summary}
        Content Analysis: {content_summary}
        
        Generate 5-10 specific, actionable SEO recommendations prioritized by impact.
        Format each recommendation as:
        - [Priority: HIGH/MEDIUM/LOW] Recommendation description
        
        Focus on technical fixes, content improvements, and competitive advantages.
        """
        
        messages = [
            SystemMessage(content="You are a Senior SEO Strategy Consultant with 10+ years of experience helping businesses improve their search engine rankings. You specialize in creating prioritized, actionable recommendations that deliver measurable results. Focus on ROI and business impact."),
            HumanMessage(content=prompt)
        ]
        
        response = llm.invoke(messages)
        recommendations = [rec.strip() for rec in response.content.split('\n') if rec.strip() and rec.strip().startswith('-')]
        state["recommendations"] = recommendations
        
    except Exception as e:
        state["errors"] = state.get("errors", []) + [f"Recommendation generation failed: {str(e)}"]
        state["recommendations"] = []
    
    return state
    
def create_report_node(state: SEOAgentState) -> SEOAgentState:
    """Create final SEO report"""
    try:
        # Start with technical analysis report if available
        report_sections = []
        
        if state["technical_analysis"]:
            # Use LLM to analyze technical data and create structured report
            technical_data = state["technical_analysis"]
            
            prompt = f"""
            Analyze the following technical SEO data and create a comprehensive technical analysis report:
            
            {technical_data}
            
            Create a well-structured technical analysis report with:
            1. Overall Performance Summary (scores and key metrics)
            2. Critical Issues (problems that need immediate attention)
            3. Performance Bottlenecks (specific technical issues affecting speed)
            4. SEO Technical Health (crawlability, indexability, meta data)
            5. Opportunities for Improvement (prioritized by impact)
            
            Format the report with clear headings using --- --- format and provide specific, actionable insights.
            Focus on the most important findings and their business impact.
            """
            
            messages = [
                SystemMessage(content="You are a Technical SEO Engineer with deep expertise in Core Web Vitals, PageSpeed optimization, and technical website performance. You excel at translating complex technical data into clear, actionable insights for developers and business stakeholders."),
                HumanMessage(content=prompt)
            ]
            
            try:
                response = llm.invoke(messages)
                report_sections.append("\n## TECHNICAL SEO ANALYSIS")
                report_sections.append(response.content)
            except Exception as e:
                # Fallback to formatted metrics if LLM fails
                technical_report = format_metrics_as_text(state["technical_analysis"])
                report_sections.append(technical_report)
        
        # Add content analysis
        if state["content_analysis"]:
            report_sections.append("\n## CONTENT ANALYSIS")
            report_sections.append(state["content_analysis"]["analysis"])
        
        
        # Add recommendations
        if state["recommendations"]:
            report_sections.append("\n## SEO RECOMMENDATIONS")
            for rec in state["recommendations"]:
                report_sections.append(rec)
        
        # Add analysis date
        report_sections.append(f"\n## REPORT GENERATED")
        report_sections.append(f"Date: {state.get('analysis_date', get_today_str())}")
        
        state["report"] = "\n".join(report_sections)
        
    except Exception as e:
        state["errors"] = state.get("errors", []) + [f"Report generation failed: {str(e)}"]
    
    return state
    
def error_handler_node(state: SEOAgentState) -> SEOAgentState:
    """Handle errors and create error report"""
    errors = state.get("errors", [])
    state["report"] = f"""
=== SEO ANALYSIS ERROR REPORT ===

URL: {state["url"]}
Date: {get_today_str()}

Errors encountered:
{chr(10).join(f"- {error}" for error in errors)}

Please resolve these issues and try again.
"""
    return state
    
# Routing functions
def route_after_validation(state: SEOAgentState) -> Literal["fetch_pagespeed", "error"]:
    return "error" if state.get("errors") else "fetch_pagespeed"

def route_after_pagespeed(state: SEOAgentState) -> Literal["technical_analysis", "error"]:
    return "error" if state.get("errors") or not state.get("raw_pagespeed_data") else "technical_analysis"

    

workflow = StateGraph(SEOAgentState)

# Add nodes
workflow.add_node("validate_url", validate_url_node)
workflow.add_node("fetch_pagespeed", fetch_pagespeed_node)
workflow.add_node("technical_analysis", technical_analysis_node)
workflow.add_node("content_analysis", content_analysis_node)
workflow.add_node("generate_recommendations", generate_recommendations_node)
workflow.add_node("create_report", create_report_node)
workflow.add_node("error_handler", error_handler_node)

# Set entry point
workflow.set_entry_point("validate_url")

# Add edges with conditional routing
workflow.add_conditional_edges(
    "validate_url",
    route_after_validation,
    {"fetch_pagespeed": "fetch_pagespeed", "error": "error_handler"}
)

workflow.add_conditional_edges(
    "fetch_pagespeed",
    route_after_pagespeed,
    {
        "technical_analysis": "technical_analysis",
        "error": "error_handler"
    }
)

workflow.add_edge("technical_analysis", "content_analysis")
workflow.add_edge("content_analysis", "generate_recommendations")
workflow.add_edge("generate_recommendations", "create_report")
workflow.add_edge("create_report", END)
workflow.add_edge("error_handler", END)

graph = workflow.compile()


if __name__ == "__main__":
    initial_state = {
        'url': 'www.ahmtrading.com.ng'
    }

    result = graph.invoke(initial_state)

    result["report"]
    print(result["report"])