#!/usr/bin/env python3
"""
AI Website Redesign Pipeline - Main Orchestrator

Runs the complete 4-step pipeline automatically:
1. Find businesses on Google Maps
2. Qualify websites needing redesign
3. Auto-generate modern designs
4. Deploy to free hosting

Usage:
    python3 run_pipeline.py "nail salons" "Sydney, Australia"
    python3 run_pipeline.py "restaurants" "Melbourne" --daily
"""

import sys
import os
import json
import subprocess
from pathlib import Path
from datetime import datetime


def run_step(step_num, script, *args):
    """Run a pipeline step and return success status."""
    print(f"\n{'='*60}")
    print(f"🚀 RUNNING STEP {step_num}")
    print(f"{'='*60}\n")
    
    cmd = [sys.executable, script] + list(args)
    
    # Python 3.6 compatibility (capture_output added in 3.7)
    result = subprocess.run(cmd) if hasattr(subprocess, 'run') else os.system(' '.join(cmd))
    
    if hasattr(result, 'returncode'):
        return result.returncode == 0
    return result == 0


def main():
    # Parse arguments
    if len(sys.argv) < 2:
        query = "nail salons"
        location = "Sydney, Australia"
    else:
        query = sys.argv[1]
        location = sys.argv[2] if len(sys.argv) > 2 else "Sydney, Australia"
    
    daily_mode = "--daily" in sys.argv
    
    print("=" * 60)
    print("🤖 AI WEBSITE REDESIGN PIPELINE")
    print("   Automated Local Business Website Modernization")
    print("=" * 60)
    print(f"\n📅 Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"🔍 Query: {query}")
    print(f"📍 Location: {location}")
    print(f"📊 Mode: {'Daily Automated' if daily_mode else 'Manual Run'}")
    
    # Get script directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    
    # Step 1: Find businesses
    success = run_step(1, "step1_google_maps_scraper.py", query, location)
    if not success:
        print("\n❌ Step 1 failed. Aborting pipeline.")
        return 1
    
    # Step 2: Qualify websites
    success = run_step(2, "step2_website_qualifier.py", "businesses.json")
    if not success:
        print("\n❌ Step 2 failed. Aborting pipeline.")
        return 1
    
    # Check if any businesses qualified
    with open("qualified.json", 'r') as f:
        data = json.load(f)
    
    qualified_count = data['summary']['qualified']
    if qualified_count == 0:
        print("\n⚠️  No businesses qualified for redesign. Pipeline complete.")
        return 0
    
    # Step 3: Redesign websites
    success = run_step(3, "step3_website_redesigner.py", "qualified.json")
    if not success:
        print("\n❌ Step 3 failed. Aborting pipeline.")
        return 1
    
    # Step 4: Deploy websites
    success = run_step(4, "step4_website_deployer.py", "redesigned/")
    if not success:
        print("\n❌ Step 4 failed. Aborting pipeline.")
        return 1
    
    # Pipeline complete
    print("\n" + "=" * 60)
    print("🎉 PIPELINE EXECUTION COMPLETE!")
    print("=" * 60)
    
    # Load final results
    with open("deployment_report.json", 'r') as f:
        report = json.load(f)
    
    print(f"""
📊 FINAL RESULTS:
   • Businesses found: {data['summary']['total_processed']}
   • Qualified for redesign: {qualified_count}
   • Websites redesigned: {report['total_deployed']}
   • Live demo URLs: {report['total_deployed']}

📁 OUTPUT FILES:
   • businesses.json - Raw business list
   • qualified.json - Qualified businesses with scores
   • deployment_report.json - Final deployment report
   • emails/ - Outreach email templates
   • redesigned/ - All redesigned websites

🔄 NEXT STEPS:
   1. Review live demo sites
   2. Send outreach emails to business owners
   3. Follow up and close deals

⏰ SCHEDULED RUNS:
   To run daily: python3 run_pipeline.py "{query}" "{location}" --daily
   Or add to crontab: 0 9 * * * cd {script_dir} && python3 run_pipeline.py
""")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
