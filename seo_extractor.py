import json
from typing import Dict, Any

def extract_key_metrics(pagespeed_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Extract important key-value pairs from PageSpeed Insights data without modification.
    
    Args:
        pagespeed_data: Raw PageSpeed Insights API response
        
    Returns:
        Dict containing only the important extracted values
    """
    lighthouse_result = pagespeed_data.get('lighthouseResult', {})
    audits = lighthouse_result.get('audits', {})
    categories = lighthouse_result.get('categories', {})
    
    # Important keys to extract
    important_keys = {
        # Basic info
        'url': lighthouse_result.get('finalUrl'),
        'fetch_time': lighthouse_result.get('fetchTime'),
        'lighthouse_version': lighthouse_result.get('lighthouseVersion'),
        
        # Category scores
        'performance_score': categories.get('performance', {}).get('score'),
        'accessibility_score': categories.get('accessibility', {}).get('score'), 
        'best_practices_score': categories.get('best-practices', {}).get('score'),
        'seo_score': categories.get('seo', {}).get('score'),
        
        # Core Web Vitals
        'largest_contentful_paint': audits.get('largest-contentful-paint'),
        'cumulative_layout_shift': audits.get('cumulative-layout-shift'),
        'total_blocking_time': audits.get('total-blocking-time'),
        'speed_index': audits.get('speed-index'),
        'first_contentful_paint': audits.get('first-contentful-paint'),
        
        # SEO audits
        'document_title': audits.get('document-title'),
        'meta_description': audits.get('meta-description'),
        'viewport': audits.get('viewport'),
        'is_crawlable': audits.get('is-crawlable'),
        'crawlable_anchors': audits.get('crawlable-anchors'),
        'canonical': audits.get('canonical'),
        'image_alt': audits.get('image-alt'),
        'font_size': audits.get('font-size'),
        'structured_data': audits.get('structured-data'),
        'robots_txt': audits.get('robots-txt'),
        'http_status_code': audits.get('http-status-code'),
        
        # Performance audits
        'unused_javascript': audits.get('unused-javascript'),
        'render_blocking_resources': audits.get('render-blocking-resources'),
        'unminified_javascript': audits.get('unminified-javascript'),
        'uses_long_cache_ttl': audits.get('uses-long-cache-ttl'),
        'uses_optimized_images': audits.get('uses-optimized-images'),
        'uses_text_compression': audits.get('uses-text-compression'),
        'dom_size': audits.get('dom-size'),
        
        # Accessibility audits
        'heading_order': audits.get('heading-order'),
        'color_contrast': audits.get('color-contrast'),
        'aria_allowed_attr': audits.get('aria-allowed-attr'),
        'aria_valid_attr_value': audits.get('aria-valid-attr-value'),
        'use_landmarks': audits.get('use-landmarks'),
        'bypass_blocks': audits.get('bypass'),
        'label': audits.get('label'),
        
        # Best practices audits
        'charset': audits.get('charset'),
        'js_libraries': audits.get('js-libraries'),
        'image_aspect_ratio': audits.get('image-aspect-ratio'),
        'geolocation_on_start': audits.get('geolocation-on-start'),
        'third_party_cookies': audits.get('third-party-cookies')
    }
    
    # Remove None values
    return {k: v for k, v in important_keys.items() if v is not None}


def format_metrics_as_text(metrics: Dict[str, Any]) -> str:
    """
    Convert metrics dictionary to formatted text output.
    
    Args:
        metrics: Dictionary of extracted metrics
        
    Returns:
        Formatted text string
    """
    text_output = []
    
    # Basic Information
    text_output.append("=== SEO ANALYSIS REPORT ===\n")
    
    if 'url' in metrics:
        text_output.append(f"URL: {metrics['url']}")
    if 'fetch_time' in metrics:
        text_output.append(f"Analysis Date: {metrics['fetch_time']}")
    if 'lighthouse_version' in metrics:
        text_output.append(f"Lighthouse Version: {metrics['lighthouse_version']}")
    
    # Category Scores
    text_output.append("\n--- OVERALL SCORES ---")
    score_keys = ['performance_score', 'accessibility_score', 'best_practices_score', 'seo_score']
    for key in score_keys:
        if key in metrics:
            score = metrics[key]
            if score is not None:
                percentage = int(score * 100) if isinstance(score, (int, float)) else score
                category = key.replace('_score', '').replace('_', ' ').title()
                text_output.append(f"{category}: {percentage}/100")
    
    # Core Web Vitals
    text_output.append("\n--- CORE WEB VITALS ---")
    cwv_keys = ['largest_contentful_paint', 'cumulative_layout_shift', 'total_blocking_time', 
                'speed_index', 'first_contentful_paint']
    for key in cwv_keys:
        if key in metrics and metrics[key]:
            audit = metrics[key]
            if isinstance(audit, dict):
                display_value = audit.get('displayValue', 'N/A')
                score = audit.get('score')
                status = "PASS" if score == 1 else "FAIL" if score == 0 else "AVERAGE"
                metric_name = key.replace('_', ' ').title()
                text_output.append(f"{metric_name}: {display_value} [{status}]")
    
    # SEO Issues
    text_output.append("\n--- SEO ANALYSIS ---")
    seo_keys = ['document_title', 'meta_description', 'viewport', 'is_crawlable', 
                'crawlable_anchors', 'canonical', 'image_alt', 'font_size', 
                'structured_data', 'robots_txt', 'http_status_code']
    for key in seo_keys:
        if key in metrics and metrics[key]:
            audit = metrics[key]
            if isinstance(audit, dict):
                score = audit.get('score')
                title = audit.get('title', key.replace('_', ' ').title())
                status = "✓ PASS" if score == 1 else "✗ FAIL" if score == 0 else "⚠ WARNING"
                text_output.append(f"{title}: {status}")
                
                # Add description for failed audits
                if score != 1 and 'description' in audit:
                    desc = audit['description'].replace('<code>', '').replace('</code>', '')
                    text_output.append(f"  └─ {desc}")
    
    # Performance Issues
    text_output.append("\n--- PERFORMANCE ISSUES ---")
    perf_keys = ['unused_javascript', 'render_blocking_resources', 'unminified_javascript',
                 'uses_long_cache_ttl', 'uses_optimized_images', 'uses_text_compression', 'dom_size']
    for key in perf_keys:
        if key in metrics and metrics[key]:
            audit = metrics[key]
            if isinstance(audit, dict):
                score = audit.get('score')
                title = audit.get('title', key.replace('_', ' ').title())
                if score is not None and score < 1:
                    display_value = audit.get('displayValue', '')
                    text_output.append(f"⚠ {title}: {display_value}")
    
    # Accessibility Issues
    text_output.append("\n--- ACCESSIBILITY ISSUES ---")
    a11y_keys = ['heading_order', 'color_contrast', 'aria_allowed_attr', 
                 'aria_valid_attr_value', 'use_landmarks', 'bypass_blocks', 'label']
    for key in a11y_keys:
        if key in metrics and metrics[key]:
            audit = metrics[key]
            if isinstance(audit, dict):
                score = audit.get('score')
                title = audit.get('title', key.replace('_', ' ').title())
                if score is not None and score < 1:
                    text_output.append(f"⚠ {title}")
    
    # Best Practices Issues
    text_output.append("\n--- BEST PRACTICES ---")
    bp_keys = ['charset', 'js_libraries', 'image_aspect_ratio', 'geolocation_on_start', 'third_party_cookies']
    for key in bp_keys:
        if key in metrics and metrics[key]:
            audit = metrics[key]
            if isinstance(audit, dict):
                score = audit.get('score')
                title = audit.get('title', key.replace('_', ' ').title())
                status = "✓ PASS" if score == 1 else "✗ FAIL" if score == 0 else "⚠ WARNING"
                text_output.append(f"{title}: {status}")
    
    return "\n".join(text_output)
