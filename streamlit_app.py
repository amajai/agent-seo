import streamlit as st
import plotly.graph_objects as go
from datetime import datetime
from seo_agent_workflow import graph

# Configure page
st.set_page_config(
    page_title="Agent SEO",
    page_icon="🤵",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 2rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        text-align: center;
    }
    
    .metric-card {
        background: #f8f9fa;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #667eea;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin-bottom: 1rem;
        color: #212529;
    }
    
    .status-good { color: #28a745; }
    .status-warning { color: #ffc107; }
    .status-poor { color: #dc3545; }
</style>
""", unsafe_allow_html=True)

def main():
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🤵 Agent SEO</h1>
        <p>Comprehensive SEO analysis powered by AI agents</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:

        
        # About
        st.markdown("### About This Tool")
        st.markdown("""
        This AI-powered SEO analyzer provides:
        - 📊 Technical SEO analysis
        - 📝 Content optimization insights
        - 🎯 Prioritized recommendations
        - 📈 Performance metrics
        """)
   
    # Main content
    st.markdown("## 🌐 Website Analysis")
    
    # URL input (not in a form)
    url = st.text_input(
        "Enter Website URL",
        placeholder="https://example.com",
        help="Enter the full URL including https://"
    )
    
    analyze_button = st.button("🔍 Analyze", type="primary", use_container_width=True)
    
    if analyze_button and url:
        run_seo_analysis(url)
    elif analyze_button and not url:
        st.error("Please enter a URL to analyze")



def run_seo_analysis(url: str):
    """Run the SEO analysis workflow"""
    
    # Use a simple spinner with informative text
    with st.spinner("🔍 Analyzing website... This may take 30-60 seconds depending on the site complexity"):
        try:
            # Prepare initial state
            initial_state = {'url': url}
            
            # Run the workflow (this is where the real work happens)
            result = graph.invoke(initial_state)
            
            # Store results
            st.session_state.analysis_result = result
            
            # Show success message
            st.success("✅ Analysis complete!")
            
            # Display results
            display_results(result)
            
        except Exception as e:
            st.error(f"💥 Analysis failed: {str(e)}")
            
            # Show some helpful tips
            with st.expander("💡 Troubleshooting Tips"):
                st.markdown("""
                **Common issues:**
                - Make sure the URL includes `https://` or `http://`
                - Check if the website is publicly accessible
                - Verify your PageSpeed API key is set in the .env file
                - Some websites may block automated requests
                """)

def display_quick_metrics(result: dict):
    """Display quick metrics in the sidebar"""
    
    if result.get('technical_analysis'):
        tech_data = result['technical_analysis']
        
        # Performance Score
        perf_score = tech_data.get('performance_score', 0)
        st.metric("Performance", f"{perf_score:.0%}")
        
        # SEO Score
        seo_score = tech_data.get('seo_score', 0)
        st.metric("SEO Score", f"{seo_score:.0%}")
        
        # Accessibility Score
        acc_score = tech_data.get('accessibility_score', 0)
        st.metric("Accessibility", f"{acc_score:.0%}")
        
        # Best Practices Score
        bp_score = tech_data.get('best_practices_score', 0)
        st.metric("Best Practices", f"{bp_score:.0%}")

def display_results(result: dict):
    """Display the complete analysis results"""
    
    st.markdown("## 📋 Analysis Results")
    
    # Check for errors first
    if result.get('errors'):
        st.error("❌ Analysis encountered errors:")
        for error in result['errors']:
            st.write(f"• {error}")
        return
    
    # Create tabs for different sections
    tab1, tab2, tab3, tab4 = st.tabs(["📊 Technical Analysis", "📝 Content Analysis", "🎯 Recommendations", "📄 Full Report"])
    
    with tab1:
        display_technical_analysis(result.get('technical_analysis', {}))
    
    with tab2:
        display_content_analysis(result.get('content_analysis', {}))
    
    with tab3:
        display_recommendations(result.get('recommendations', []))
    
    with tab4:
        display_full_report(result.get('report', ''))

def display_technical_analysis(tech_data: dict):
    """Display technical analysis with charts"""
    
    if not tech_data:
        st.info("No technical analysis data available")
        return
    
    # Scores overview
    st.markdown("### 🏆 Lighthouse Scores")
    
    col1, col2, col3, col4 = st.columns(4)
    
    scores = {
        'Performance': tech_data.get('performance_score', 0),
        'SEO': tech_data.get('seo_score', 0), 
        'Accessibility': tech_data.get('accessibility_score', 0),
        'Best Practices': tech_data.get('best_practices_score', 0)
    }
    
    # Display score cards
    for i, (label, score) in enumerate(scores.items()):
        with [col1, col2, col3, col4][i]:
            color = get_score_color(score)
            st.markdown(f"""
            <div class="metric-card">
                <h4>{label}</h4>
                <h2 style="color: {color};">{score:.0%}</h2>
                <span class="status-{get_score_status(score)}">{get_score_label(score)}</span>
            </div>
            """, unsafe_allow_html=True)
    
    # Create score chart
    fig = create_score_chart(scores)
    st.plotly_chart(fig, use_container_width=True)
    
    # Core Web Vitals
    st.markdown("### ⚡ Core Web Vitals")
    
    cwv_metrics = {
        'Largest Contentful Paint': tech_data.get('largest_contentful_paint', {}),
        'First Contentful Paint': tech_data.get('first_contentful_paint', {}),
        'Cumulative Layout Shift': tech_data.get('cumulative_layout_shift', {}),
        'Total Blocking Time': tech_data.get('total_blocking_time', {})
    }
    
    cwv_col1, cwv_col2 = st.columns(2)
    
    for i, (metric, data) in enumerate(cwv_metrics.items()):
        if data and isinstance(data, dict):
            col = cwv_col1 if i % 2 == 0 else cwv_col2
            with col:
                display_value = data.get('displayValue', 'N/A')
                score = data.get('score', 0)
                color = get_score_color(score)
                
                st.markdown(f"""
                <div class="metric-card">
                    <h5>{metric}</h5>
                    <h3 style="color: {color};">{display_value}</h3>
                    <div class="status-{get_score_status(score)}">{get_score_label(score)}</div>
                </div>
                """, unsafe_allow_html=True)

def display_content_analysis(content_data: dict):
    """Display content analysis results"""
    
    if not content_data:
        st.info("No content analysis data available")
        return
    
    analysis = content_data.get('analysis', '')
    if analysis:
        st.markdown(analysis)
    else:
        st.info("No content analysis available")

def display_recommendations(recommendations: list):
    """Display SEO recommendations"""
    
    if not recommendations:
        st.info("No recommendations available")
        return
    
    st.markdown("### 🎯 Prioritized Recommendations")
    
    # Group recommendations by priority
    high_priority = [r for r in recommendations if 'HIGH' in r.upper()]
    medium_priority = [r for r in recommendations if 'MEDIUM' in r.upper()]
    low_priority = [r for r in recommendations if 'LOW' in r.upper()]
    other = [r for r in recommendations if r not in high_priority + medium_priority + low_priority]
    
    # Display by priority
    if high_priority:
        st.markdown("#### 🔴 High Priority")
        for rec in high_priority:
            st.markdown(f"• {rec}")
    
    if medium_priority:
        st.markdown("#### 🟡 Medium Priority")
        for rec in medium_priority:
            st.markdown(f"• {rec}")
    
    if low_priority:
        st.markdown("#### 🟢 Low Priority")
        for rec in low_priority:
            st.markdown(f"• {rec}")
    
    if other:
        st.markdown("#### 📋 General Recommendations")
        for rec in other:
            st.markdown(f"• {rec}")

def display_full_report(report: str):
    """Display the full report"""
    
    if not report:
        st.info("No full report available")
        return
    
    # Add download button at the top of full report tab
    st.download_button(
        label="📥 Download Full Report",
        data=report,
        file_name=f"seo_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
        mime="text/plain",
        help="Download the complete SEO analysis report",
        use_container_width=True
    )
    
    st.markdown("---")
    
    # Display report
    st.markdown("### 📄 Complete Analysis Report")
    st.markdown(report)

def create_score_chart(scores: dict):
    """Create a radar chart for Lighthouse scores"""
    
    categories = list(scores.keys())
    values = [score * 100 for score in scores.values()]
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatterpolar(
        r=values,
        theta=categories,
        fill='toself',
        name='Lighthouse Scores',
        fillcolor='rgba(102, 126, 234, 0.3)',
        line_color='rgba(102, 126, 234, 1)',
        line_width=3
    ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 100]
            )),
        showlegend=False,
        title="Lighthouse Scores Overview",
        font_size=12
    )
    
    return fig

def get_score_color(score: float) -> str:
    """Get color based on score"""
    if score >= 0.9:
        return "#28a745"  # Green
    elif score >= 0.5:
        return "#ffc107"  # Yellow
    else:
        return "#dc3545"  # Red

def get_score_status(score: float) -> str:
    """Get status class based on score"""
    if score >= 0.9:
        return "good"
    elif score >= 0.5:
        return "warning"
    else:
        return "poor"

def get_score_label(score: float) -> str:
    """Get label based on score"""
    if score >= 0.9:
        return "Good"
    elif score >= 0.5:
        return "Needs Improvement"
    else:
        return "Poor"


if __name__ == "__main__":
    main()