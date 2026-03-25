#!/usr/bin/env python3
"""
Step 3: Website Redesigner - Auto-generate modern websites

This script:
1. Takes qualified businesses from Step 2
2. Extracts business info from their existing website
3. Generates modern, responsive HTML/CSS design
4. Populates with business content and stock photos
5. Saves redesigned sites to output folder

Usage: python3 step3_website_redesigner.py qualified.json
"""

import json
import sys
import os
from pathlib import Path
from datetime import datetime


def load_qualified(filepath):
    """Load qualified businesses from JSON file."""
    with open(filepath, 'r') as f:
        return json.load(f)


def extract_business_info(website_url):
    """
    Extract business information from existing website.
    
    In production, this would:
    1. Use browser.py to navigate to the website
    2. Extract: business name, services, about, contact, photos
    3. Return structured data
    
    For now, returns simulated data.
    """
    # Simulated extraction for demo
    # In production, use: browser.py {url} "Extract business name, services, about text, contact info, images"
    
    return {
        "services": [
            "Gel Manicure",
            "Acrylic Nails",
            "Nail Art",
            "Pedicure",
            "Shellac",
            "Nail Repair"
        ],
        "about": "Professional nail care and beauty services with experienced technicians. We use only premium products and follow strict hygiene standards.",
        "contact": {
            "phone": "+61 2 9XXX XXXX",
            "email": "info@business.com.au",
            "hours": "Mon-Sun: 10:00 AM - 7:00 PM"
        },
        "images": [
            "https://images.unsplash.com/photo-1604654894610-df63bc536371?w=800",
            "https://images.unsplash.com/photo-1519014816548-bf5fe059e98b?w=800",
            "https://images.unsplash.com/photo-1522337360705-8754d8722c6b?w=800"
        ]
    }


def generate_modern_html(business, business_info):
    """
    Generate modern, responsive HTML for the business website.
    
    Uses premium design system:
    - Clean typography (Inter font)
    - Modern color palette
    - Responsive grid layout
    - Smooth animations
    - Professional spacing
    """
    
    name = business['name']
    rating = business['rating']
    address = business['address']
    services = business_info['services']
    about = business_info['about']
    contact = business_info['contact']
    images = business_info['images']
    
    # Generate service cards HTML
    services_html = ""
    for service in services:
        services_html += f"""
            <div class="service-card">
                <div class="service-icon">💅</div>
                <h3>{service}</h3>
            </div>"""
    
    # Generate gallery HTML
    gallery_html = ""
    for img in images[:3]:
        gallery_html += f"""
            <div class="gallery-item">
                <img src="{img}" alt="Nail art" loading="lazy">
            </div>"""
    
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{name} | Professional Nail Salon</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <style>
        :root {{
            --primary: #D4A574;
            --primary-dark: #B8956A;
            --secondary: #1A1A1A;
            --bg: #FAFAFA;
            --white: #FFFFFF;
            --gray: #6B7280;
            --light-gray: #F3F4F6;
            --shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
            --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
        }}
        
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            background: var(--bg);
            color: var(--secondary);
            line-height: 1.6;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            padding: 0 20px;
        }}
        
        /* Header */
        header {{
            background: var(--white);
            box-shadow: var(--shadow);
            position: sticky;
            top: 0;
            z-index: 100;
        }}
        
        nav {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 20px 0;
        }}
        
        .logo {{
            font-size: 24px;
            font-weight: 700;
            color: var(--primary);
        }}
        
        .nav-links {{
            display: flex;
            gap: 32px;
            list-style: none;
        }}
        
        .nav-links a {{
            text-decoration: none;
            color: var(--secondary);
            font-weight: 500;
            transition: color 0.3s;
        }}
        
        .nav-links a:hover {{
            color: var(--primary);
        }}
        
        /* Hero */
        .hero {{
            background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%);
            color: var(--white);
            padding: 100px 0;
            text-align: center;
        }}
        
        .hero h1 {{
            font-size: 48px;
            font-weight: 700;
            margin-bottom: 20px;
        }}
        
        .hero p {{
            font-size: 20px;
            opacity: 0.95;
            max-width: 600px;
            margin: 0 auto 30px;
        }}
        
        .rating {{
            display: inline-flex;
            align-items: center;
            gap: 8px;
            background: rgba(255,255,255,0.2);
            padding: 12px 24px;
            border-radius: 50px;
            font-weight: 600;
        }}
        
        /* Services */
        .services {{
            padding: 80px 0;
            background: var(--white);
        }}
        
        .section-title {{
            text-align: center;
            font-size: 36px;
            font-weight: 700;
            margin-bottom: 16px;
        }}
        
        .section-subtitle {{
            text-align: center;
            color: var(--gray);
            margin-bottom: 60px;
        }}
        
        .services-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 24px;
        }}
        
        .service-card {{
            background: var(--bg);
            padding: 32px;
            border-radius: 12px;
            text-align: center;
            transition: transform 0.3s, box-shadow 0.3s;
        }}
        
        .service-card:hover {{
            transform: translateY(-4px);
            box-shadow: var(--shadow-lg);
        }}
        
        .service-icon {{
            font-size: 48px;
            margin-bottom: 16px;
        }}
        
        .service-card h3 {{
            font-size: 20px;
            font-weight: 600;
        }}
        
        /* Gallery */
        .gallery {{
            padding: 80px 0;
        }}
        
        .gallery-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 16px;
        }}
        
        .gallery-item img {{
            width: 100%;
            height: 300px;
            object-fit: cover;
            border-radius: 12px;
            transition: transform 0.3s;
        }}
        
        .gallery-item img:hover {{
            transform: scale(1.02);
        }}
        
        /* About */
        .about {{
            padding: 80px 0;
            background: var(--white);
        }}
        
        .about-content {{
            max-width: 800px;
            margin: 0 auto;
            text-align: center;
        }}
        
        .about p {{
            font-size: 18px;
            color: var(--gray);
            line-height: 1.8;
        }}
        
        /* Contact */
        .contact {{
            padding: 80px 0;
            background: var(--secondary);
            color: var(--white);
        }}
        
        .contact-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 40px;
            margin-top: 40px;
        }}
        
        .contact-item h3 {{
            font-size: 18px;
            margin-bottom: 12px;
            color: var(--primary);
        }}
        
        .contact-item p {{
            opacity: 0.9;
        }}
        
        /* Footer */
        footer {{
            background: #000;
            color: var(--gray);
            padding: 40px 0;
            text-align: center;
        }}
        
        /* Mobile */
        @media (max-width: 768px) {{
            .hero h1 {{
                font-size: 32px;
            }}
            
            .nav-links {{
                display: none;
            }}
            
            .section-title {{
                font-size: 28px;
            }}
        }}
    </style>
</head>
<body>
    <header>
        <div class="container">
            <nav>
                <div class="logo">{name}</div>
                <ul class="nav-links">
                    <li><a href="#services">Services</a></li>
                    <li><a href="#gallery">Gallery</a></li>
                    <li><a href="#about">About</a></li>
                    <li><a href="#contact">Contact</a></li>
                </ul>
            </nav>
        </div>
    </header>

    <section class="hero">
        <div class="container">
            <h1>{name}</h1>
            <p>Professional nail care and beauty services in the heart of Sydney</p>
            <div class="rating">
                <span>⭐</span>
                <span>{rating} stars on Google</span>
            </div>
        </div>
    </section>

    <section id="services" class="services">
        <div class="container">
            <h2 class="section-title">Our Services</h2>
            <p class="section-subtitle">Premium nail care tailored to you</p>
            <div class="services-grid">
                {services_html}
            </div>
        </div>
    </section>

    <section id="gallery" class="gallery">
        <div class="container">
            <h2 class="section-title">Our Work</h2>
            <p class="section-subtitle">Beautiful nail art and designs</p>
            <div class="gallery-grid">
                {gallery_html}
            </div>
        </div>
    </section>

    <section id="about" class="about">
        <div class="container">
            <h2 class="section-title">About Us</h2>
            <div class="about-content">
                <p>{about}</p>
            </div>
        </div>
    </section>

    <section id="contact" class="contact">
        <div class="container">
            <h2 class="section-title">Visit Us</h2>
            <div class="contact-grid">
                <div class="contact-item">
                    <h3>📍 Address</h3>
                    <p>{address}</p>
                </div>
                <div class="contact-item">
                    <h3>📞 Phone</h3>
                    <p>{contact['phone']}</p>
                </div>
                <div class="contact-item">
                    <h3>🕐 Hours</h3>
                    <p>{contact['hours']}</p>
                </div>
            </div>
        </div>
    </section>

    <footer>
        <div class="container">
            <p>&copy; {datetime.now().year} {name}. All rights reserved.</p>
        </div>
    </footer>
</body>
</html>"""
    
    return html


def redesign_website(business, output_dir="redesigned"):
    """
    Redesign a single business website.
    
    Returns: dict with redesign info
    """
    name = business['name']
    safe_name = name.replace(' ', '_').replace('/', '_').replace("'", "")
    
    print(f"\n🎨 Redesigning: {name}")
    
    # Extract info from existing site
    business_info = extract_business_info(business['website_url'])
    
    # Generate modern HTML
    html = generate_modern_html(business, business_info)
    
    # Create output directory
    business_dir = f"{output_dir}/{safe_name}"
    os.makedirs(business_dir, exist_ok=True)
    
    # Save HTML
    html_path = f"{business_dir}/index.html"
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(html)
    
    print(f"   ✅ Saved: {html_path}")
    
    return {
        "business_name": name,
        "output_dir": business_dir,
        "html_path": html_path,
        "business_info": business_info
    }


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 step3_website_redesigner.py <qualified.json>")
        sys.exit(1)
    
    input_file = sys.argv[1]
    
    if not os.path.exists(input_file):
        print(f"❌ File not found: {input_file}")
        sys.exit(1)
    
    print("=" * 60)
    print("🎨 STEP 3: WEBSITE REDESIGNER")
    print("   Auto-generating modern websites")
    print("=" * 60)
    
    # Load qualified businesses
    data = load_qualified(input_file)
    qualified = data['qualified']
    
    print(f"\n📦 Found {len(qualified)} qualified businesses")
    
    # Create output directory
    output_dir = "redesigned"
    os.makedirs(output_dir, exist_ok=True)
    
    # Redesign each website
    redesigned = []
    for business in qualified:
        result = redesign_website(business, output_dir)
        redesigned.append(result)
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 SUMMARY")
    print("=" * 60)
    print(f"   ✅ Redesigned {len(redesigned)} websites")
    print(f"   📁 Output: {output_dir}/")
    
    print("\n🎯 REDESIGNED WEBSITES:")
    for site in redesigned:
        print(f"   • {site['business_name']}")
        print(f"     Path: {site['html_path']}")
    
    print("\n" + "=" * 60)
    print("✅ Step 3 Complete!")
    print("   Next: Step 4 - Deploy to hosting")
    print("=" * 60)
    
    return redesigned


if __name__ == "__main__":
    main()
