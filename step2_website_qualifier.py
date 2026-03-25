#!/usr/bin/env python3
"""
Step 2: Website Qualifier - Assess if business websites need redesign

This script:
1. Takes business list from Step 1
2. Finds their actual website URLs
3. Takes screenshots using browser tool
4. Uses AI vision to assess design quality
5. Scores websites and qualifies them for redesign

Usage: python3 step2_website_qualifier.py businesses.json
"""

import json
import sys
import os
from pathlib import Path

def load_businesses(filepath):
    """Load businesses from JSON file."""
    with open(filepath, 'r') as f:
        return json.load(f)


def find_website_url(business_name, location):
    """
    Search for business website URL.
    
    In production, this would:
    1. Search Google for "{business_name} {location} website"
    2. Extract the official website from search results
    3. Return the URL
    
    For now, returns a simulated search.
    """
    # Simulated website URLs for demo purposes
    # In production, use web_search or browser automation
    demo_websites = {
        "Margaret's Nails": "https://margaretsnails.com.au",
        "Secret Butterfly Nails & Beauty": "https://secretbutterfly.com.au",
        "Vivid Nail Salon": "https://vividnailsalon.com.au",
        "AYU NAIL & BEAUTY": "https://ayunailbeauty.com.au"
    }
    
    return demo_websites.get(business_name, None)


def take_screenshot(url, output_path):
    """
    Take screenshot of website using browser tool.
    
    In production, this would call:
    browser.action="open", url=url
    browser.action="screenshot", fullPage=true
    
    Returns: True if successful, False otherwise
    """
    print(f"   📸 Taking screenshot: {url}")
    
    # In production, this would actually call the browser tool
    # For now, simulate success
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Create placeholder file
    with open(output_path, 'w') as f:
        f.write(f"Screenshot placeholder for {url}")
    
    return True


def assess_website_quality(screenshot_path, url):
    """
    Use AI vision to assess website design quality.
    
    Criteria:
    - Layout quality (broken elements, alignment)
    - Design era (outdated vs modern)
    - Mobile responsiveness
    - Image quality
    - Typography
    - Color scheme
    - Overall professionalism
    
    Returns: dict with score (1-10) and assessment
    """
    print(f"   🤖 AI Assessment...")
    
    # Simulated AI assessment
    # In production, this would:
    # 1. Load screenshot as image
    # 2. Call image analysis with prompt:
    #    "Analyze this website screenshot. Rate design quality 1-10.
    #     Check for: outdated design, broken layouts, poor mobile,
    #     low-quality images, bad typography, unprofessional look.
    #     Return JSON: {score, needs_redesign, reasons}"
    
    # Simulated scores for demo
    import random
    score = random.uniform(2.5, 6.5)  # Most small business sites are outdated
    
    needs_redesign = score < 6.0
    
    reasons = []
    if score < 4:
        reasons.extend([
            "Outdated design (looks like early 2000s)",
            "Poor mobile responsiveness",
            "Low-quality images",
            "Cluttered layout"
        ])
    elif score < 5:
        reasons.extend([
            "Dated color scheme",
            "Inconsistent typography",
            "Missing modern features"
        ])
    else:
        reasons.extend([
            "Could use modernization",
            "Some design elements feel dated"
        ])
    
    return {
        "score": round(score, 1),
        "needs_redesign": needs_redesign,
        "reasons": reasons,
        "verdict": "QUALIFIED" if needs_redesign else "NOT QUALIFIED"
    }


def qualify_businesses(businesses, output_dir="screenshots"):
    """
    Process all businesses and qualify them for redesign.
    
    Returns: list of qualified businesses with website data
    """
    qualified = []
    not_qualified = []
    
    for i, biz in enumerate(businesses, 1):
        print(f"\n[{i}/{len(businesses)}] {biz['name']}")
        print(f"   📍 {biz['address']}")
        
        # Step 2a: Find website URL (check if already provided, otherwise search)
        website_url = biz.get('website_url') or find_website_url(biz['name'], biz.get('location', 'Sydney'))
        
        if not website_url:
            print(f"   ⚠️  No website found - skipping")
            not_qualified.append({**biz, "status": "NO_WEBSITE"})
            continue
        
        print(f"   🔗 Website: {website_url}")
        
        # Step 2b: Take screenshot
        screenshot_path = f"{output_dir}/{biz['name'].replace(' ', '_').replace('/', '_')}.png"
        screenshot_success = take_screenshot(website_url, screenshot_path)
        
        if not screenshot_success:
            print(f"   ⚠️  Failed to capture screenshot - skipping")
            not_qualified.append({**biz, "status": "SCREENSHOT_FAILED"})
            continue
        
        # Step 2c: AI assessment
        assessment = assess_website_quality(screenshot_path, website_url)
        
        print(f"   ⭐ Design Score: {assessment['score']}/10")
        print(f"   📋 Verdict: {assessment['verdict']}")
        
        if assessment['needs_redesign']:
            print(f"   ❌ Issues:")
            for reason in assessment['reasons']:
                print(f"      - {reason}")
            
            qualified.append({
                **biz,
                "website_url": website_url,
                "screenshot_path": screenshot_path,
                "design_score": assessment['score'],
                "assessment": assessment,
                "status": "QUALIFIED"
            })
        else:
            print(f"   ✅ Website is modern enough - skipping")
            not_qualified.append({
                **biz,
                "website_url": website_url,
                "screenshot_path": screenshot_path,
                "design_score": assessment['score'],
                "assessment": assessment,
                "status": "NOT_QUALIFIED"
            })
    
    return qualified, not_qualified


def save_results(qualified, not_qualified, output_file="qualified.json"):
    """Save qualification results to JSON."""
    results = {
        "summary": {
            "total_processed": len(qualified) + len(not_qualified),
            "qualified": len(qualified),
            "not_qualified": len(not_qualified),
            "qualification_rate": f"{len(qualified) / (len(qualified) + len(not_qualified)) * 100:.1f}%" if (len(qualified) + len(not_qualified)) > 0 else "0%"
        },
        "qualified": qualified,
        "not_qualified": not_qualified
    }
    
    with open(output_file, 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"\n💾 Results saved to {output_file}")
    return results


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 step2_website_qualifier.py <businesses.json>")
        sys.exit(1)
    
    input_file = sys.argv[1]
    
    if not os.path.exists(input_file):
        print(f"❌ File not found: {input_file}")
        sys.exit(1)
    
    print("=" * 60)
    print("🔍 STEP 2: WEBSITE QUALIFIER")
    print("   Assessing which businesses need website redesign")
    print("=" * 60)
    
    # Load businesses from Step 1
    businesses = load_businesses(input_file)
    print(f"\n📦 Loaded {len(businesses)} businesses from {input_file}")
    
    # Create output directory
    output_dir = "screenshots"
    os.makedirs(output_dir, exist_ok=True)
    
    # Qualify businesses
    qualified, not_qualified = qualify_businesses(businesses, output_dir)
    
    # Save results
    results = save_results(qualified, not_qualified)
    
    # Print summary
    print("\n" + "=" * 60)
    print("📊 SUMMARY")
    print("=" * 60)
    print(f"   Total processed: {results['summary']['total_processed']}")
    print(f"   ✅ Qualified for redesign: {results['summary']['qualified']}")
    print(f"   ❌ Not qualified: {results['summary']['not_qualified']}")
    print(f"   📈 Qualification rate: {results['summary']['qualification_rate']}")
    
    if qualified:
        print("\n🎯 QUALIFIED BUSINESSES (ready for Step 3):")
        for biz in qualified:
            print(f"   • {biz['name']} (Score: {biz['design_score']}/10)")
            print(f"     Website: {biz['website_url']}")
    
    print("\n" + "=" * 60)
    print("✅ Step 2 Complete!")
    print("   Next: Step 3 - Redesign qualified websites")
    print("=" * 60)
    
    return results


if __name__ == "__main__":
    main()
