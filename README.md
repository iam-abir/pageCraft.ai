# PageCraft AI 🚀

> Turn any business description into a fully designed, live website in under 10 seconds.

**Built for a hackathon. Zero dependencies beyond Python + Flask.**

---

## ⚡ Quick Start (2 minutes)

### 1. Get the code
```bash
git clone <your-repo>
cd pagecraft-ai
```

### 2. Set your Anthropic API key
```bash
export ANTHROPIC_API_KEY=sk-ant-your-key-here
```

### 3. Run it
```bash
python3 server.py
```

Open **http://localhost:5000** — you're live.

---

## 🚀 Deploy to production (Render.com — free)

1. Push to GitHub
2. Go to [render.com](https://render.com) → New Web Service
3. Connect your repo
4. Set:
   - **Build command:** `pip install flask`
   - **Start command:** `python3 server.py`
   - **Environment variable:** `ANTHROPIC_API_KEY` = your key
5. Deploy → get your public URL

**That's it. Share the URL with judges.**

---

## How it works

```
User types business name + description
        ↓
POST /api/generate
        ↓
Claude Sonnet analyzes the business
        ↓
Returns JSON: colors, copy, services, testimonial, contact
        ↓
Saved to data/sites/{id}.json
        ↓
User redirected to /site/{id}
        ↓
Beautiful website rendered instantly
        ↓
Shareable URL works for anyone
```

---

## Demo script (for judges)

1. Open the app live
2. Type: **"Dhaka Street Kitchen"** / **"Bangladeshi street food restaurant"**
3. Click Generate
4. In ~8 seconds → a complete, beautiful website
5. Copy the URL, open in a new tab — it works for anyone

---

## Project structure

```
pagecraft-ai/
├── server.py          # Flask backend — all API logic
├── public/
│   ├── index.html     # Homepage generator UI
│   └── site.html      # Generated site viewer
├── data/sites/        # Auto-created, stores site JSONs
└── README.md
```

---

## Stack

- **Backend:** Python + Flask (zero npm, zero build step)
- **AI:** Anthropic Claude Sonnet 
- **Frontend:** Vanilla HTML/CSS/JS (loads in milliseconds)
- **Storage:** Local filesystem JSON (upgrade to Redis for production)
- **Fonts:** Google Fonts (Inter + Playfair Display)

---

## What v1 does

- ✅ AI-generated tagline, hero copy, about, services, testimonial, contact
- ✅ Unique color scheme per business type
- ✅ Live shareable URL
- ✅ Beautiful dark-themed generated sites  
- ✅ Mobile responsive
- ✅ Copy-link button in banner
- ✅ Example businesses on homepage

## What v2 would add

- Drag-and-drop visual editor
- Custom domain support
- Facebook/Instagram API integration  
- User accounts & site dashboard
- Multiple layout templates
- Analytics

---

*Built with PageCraft AI*
