#!/usr/bin/env python3
"""
PageCraft AI — Flask backend
Run: python3 server.py
Then open: http://localhost:5000
"""

import os
import json
import secrets
from pathlib import Path
from flask import Flask, request, jsonify, send_from_directory, abort
import urllib.request
import urllib.error

app = Flask(__name__, static_folder='public')
DATA_DIR = Path('data/sites')
DATA_DIR.mkdir(parents=True, exist_ok=True)

ANTHROPIC_API_KEY = os.environ.get('ANTHROPIC_API_KEY', '')


def call_claude(business_name, business_niche):
    prompt = f"""You are a web designer and copywriter creating a complete website for a business.

Business name: {business_name}
Business description: {business_niche}

Return ONLY a valid JSON object (no markdown, no explanation, no code fences) with this exact structure:
{{
  "businessName": "string",
  "tagline": "short punchy tagline max 8 words",
  "heroHeadline": "compelling hero headline max 10 words",
  "heroSubtext": "one sentence that expands on the headline max 20 words",
  "about": "2-3 sentences describing the business warmly and authentically",
  "services": [
    {{ "name": "service name", "description": "one sentence description", "icon": "single emoji" }},
    {{ "name": "service name", "description": "one sentence description", "icon": "single emoji" }},
    {{ "name": "service name", "description": "one sentence description", "icon": "single emoji" }},
    {{ "name": "service name", "description": "one sentence description", "icon": "single emoji" }}
  ],
  "colorScheme": {{
    "primary": "#hex vivid brand color",
    "secondary": "#hex complementary color",
    "bg": "#hex dark background like #0d0d1a or #0f1117",
    "text": "#ffffff"
  }},
  "ctaText": "call to action button text max 5 words",
  "ctaSubtext": "short supporting line max 8 words",
  "testimonial": {{
    "quote": "realistic glowing customer testimonial 1-2 sentences",
    "author": "realistic customer name",
    "role": "their description e.g. Regular customer"
  }},
  "contactInfo": {{
    "phone": "realistic local phone number",
    "email": "realistic email for this business",
    "address": "realistic address appropriate to the location",
    "hours": "typical business hours"
  }},
  "seo": {{
    "title": "SEO page title max 60 chars",
    "description": "meta description max 155 chars"
  }}
}}"""

    payload = json.dumps({
        "model": "claude-sonnet-4-6",
        "max_tokens": 1500,
        "messages": [{"role": "user", "content": prompt}]
    }).encode('utf-8')

    req = urllib.request.Request(
        'https://api.anthropic.com/v1/messages',
        data=payload,
        headers={
            'Content-Type': 'application/json',
            'x-api-key': ANTHROPIC_API_KEY,
            'anthropic-version': '2023-06-01',
        },
        method='POST'
    )

    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode('utf-8'))

    text = data['content'][0]['text'].strip()
    # Strip markdown fences if present
    if text.startswith('```'):
        text = text.split('\n', 1)[1] if '\n' in text else text
        if text.endswith('```'):
            text = text.rsplit('```', 1)[0]
    return json.loads(text.strip())


@app.route('/api/generate', methods=['POST'])
def generate():
    if not ANTHROPIC_API_KEY:
        return jsonify({'error': 'ANTHROPIC_API_KEY not set. Add it to your environment.'}), 500

    body = request.get_json()
    business_name = (body.get('businessName') or '').strip()
    business_niche = (body.get('businessNiche') or '').strip()

    if not business_name or not business_niche:
        return jsonify({'error': 'Missing fields'}), 400

    try:
        site_data = call_claude(business_name, business_niche)
        site_data['generatedAt'] = __import__('datetime').datetime.utcnow().isoformat()
        site_id = secrets.token_hex(4)
        (DATA_DIR / f'{site_id}.json').write_text(json.dumps(site_data, ensure_ascii=False, indent=2))
        return jsonify({'id': site_id})
    except Exception as e:
        print(f'Generation error: {e}')
        return jsonify({'error': str(e)}), 500


@app.route('/api/sites/<site_id>')
def get_site(site_id):
    path = DATA_DIR / f'{site_id}.json'
    if not path.exists():
        return jsonify({'error': 'Not found'}), 404
    return jsonify(json.loads(path.read_text()))


@app.route('/')
def index():
    return send_from_directory('public', 'index.html')


@app.route('/site/<site_id>')
def site_page(site_id):
    return send_from_directory('public', 'site.html')


@app.route('/<path:filename>')
def static_files(filename):
    return send_from_directory('public', filename)


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    print(f'\n🚀 PageCraft AI running at http://localhost:{port}')
    print(f'   API key: {"✅ set" if ANTHROPIC_API_KEY else "❌ MISSING — set ANTHROPIC_API_KEY env var"}\n')
    app.run(debug=True, host='0.0.0.0', port=port)
