from pathlib import Path

PROJECT_NAME = "AI-Quality-Platform"

folders = [

    # Backend
    "backend/app",
    "backend/app/api",
    "backend/app/api/v1",
    "backend/app/api/v1/endpoints",

    "backend/app/core",
    "backend/app/config",

    "backend/app/database",
    "backend/app/database/models",
    "backend/app/database/crud",

    "backend/app/services",

    "backend/app/ai",

    "backend/app/parsers",

    "backend/app/reporting",

    "backend/app/schemas",

    "backend/app/utils",

    "backend/tests",

    # Frontend
    "frontend/public",

    "frontend/src",

    "frontend/src/api",
    "frontend/src/assets",

    "frontend/src/components",
    "frontend/src/components/common",
    "frontend/src/components/charts",
    "frontend/src/components/layout",

    "frontend/src/pages",

    "frontend/src/hooks",

    "frontend/src/services",

    "frontend/src/utils",

    "frontend/src/context",

    "frontend/src/styles",

    # Android Collector
    "android_collector",

    # AI Models
    "models",

    # Sample Data
    "sample_logs",

    # Reports
    "reports/pdf",
    "reports/html",
    "reports/json",

    # Docker
    "docker",

    # Kubernetes (Future)
    "k8s",

    # GitHub Actions
    ".github/workflows",

    # Documentation
    "docs",

    # Scripts
    "scripts",

    # Config
    "config",

    # Deployment
    "deployment",

    # Monitoring
    "monitoring",

    # Temp
    "temp",

    # Logs
    "logs",

    # Output
    "output",

]

files = [

    # Root
    "README.md",
    ".gitignore",
    ".env",
    ".env.example",
    "docker-compose.yml",

    # Backend
    "backend/requirements.txt",
    "backend/Dockerfile",

    "backend/app/main.py",

    "backend/app/core/__init__.py",
    "backend/app/config/__init__.py",

    "backend/app/database/__init__.py",
    "backend/app/database/db.py",

    "backend/app/database/models/__init__.py",

    "backend/app/database/crud/__init__.py",

    "backend/app/api/__init__.py",
    "backend/app/api/v1/__init__.py",
    "backend/app/api/v1/router.py",

    "backend/app/services/__init__.py",

    "backend/app/ai/__init__.py",
    "backend/app/ai/llm_engine.py",

    "backend/app/parsers/__init__.py",
    "backend/app/parsers/log_parser.py",

    "backend/app/reporting/__init__.py",
    "backend/app/reporting/report_generator.py",

    "backend/app/schemas/__init__.py",

    "backend/app/utils/__init__.py",

    "backend/tests/test_api.py",

    # Frontend
    "frontend/package.json",

    "frontend/src/index.js",
    "frontend/src/App.js",

    "frontend/src/api/api.js",

    "frontend/src/context/AppContext.js",

    "frontend/src/styles/theme.js",

    # Android Collector
    "android_collector/collector.py",
    "android_collector/adb.py",

    # Scripts
    "scripts/start_backend.sh",
    "scripts/start_frontend.sh",

    # Monitoring
    "monitoring/prometheus.yml",

    # Config
    "config/settings.yaml",

]

root = Path(PROJECT_NAME)

for folder in folders:
    (root / folder).mkdir(parents=True, exist_ok=True)

for file in files:
    path = root / file
    path.parent.mkdir(parents=True, exist_ok=True)

    if not path.exists():
        path.touch()

print("=" * 60)
print("✅ Project structure created successfully!")
print(f"📁 Root Folder: {PROJECT_NAME}")
print("=" * 60)