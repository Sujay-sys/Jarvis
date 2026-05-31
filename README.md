# J.A.R.V.I.S. — AI Core Interface

J.A.R.V.I.S. (Just A Rather Very Intelligent System) is a sleek, responsive web-based AI assistant dashboard designed with a sci-fi tactical aesthetic. Powered by a **Flask (Python)** backend and an optimized **Groq API** pipeline using the `llama-3.3-70b-versatile` model, it serves lightning-fast, highly structured answers, code breakdowns, and technical explanations.

---

#🚀 Key Features

> **Sleek Sci-Fi UI/UX:** Built using custom Tailwind CSS with glowing accents, animated status tracking elements (`READY`, `THINKING`), and specialized sidebar layout sections.
> **Highly Structured Responses:** Deep-linked engine configurations ensure all system text answers utilize uppercase headers, crisp metric layouts, and step-by-step block variations instead of dense walls of text.
> **Drag-and-Drop Ingestion:** Fully functional frontend listener interface capable of capturing local documentation uploads dropped directly anywhere into the workspace canvas.
> **Advanced Environment Isolation:** Keeps critical credentials and cloud parameters strictly detached from source code pipelines using a localized `.env` configuration mapping.

---

## 📂 Project Architecture

```text
├── templates/
│   └── index.html      # Frontend HTML5, Tailwind CSS, & Live Stream JavaScript
├── .gitignore          # Target Exclusion Definitions for GitHub Safety
├── App.py              # Main Flask Backend Processing Server
└── Requirements.txt    # Mandatory Python Dependency Bundles
