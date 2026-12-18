# Changes Since Stable Baseline

Baseline: `origin/main` at `b6d9aee`.

## Added

- Added BookVision preview screenshots and embedded them in the project documentation.
- Added shared LLM initialization in `tools/llm.py` and refactored prompt generation and summarization around the updated LangChain workflow.
- Added a responsive editorial-style Streamlit interface for entering book details, uploading a page, and reviewing generated imagery and analysis.
- Added a React 19 and TypeScript frontend with Vite, shadcn/ui, Lucide icons, responsive gallery views, theme switching, image validation, and FastAPI integration.

## Changed

- Refactored the page-processing agent and backend to use the updated LangChain flow and cleaner JSON response parsing.
- Corrected model references, exposed evaluation metrics in the application, and cleaned up dependency declarations.
- Updated the README with React and Streamlit startup instructions, frontend dependencies, current usage, screenshots, and project details.
- Kept Streamlit available as a legacy fallback while making the React frontend the primary UI; both retain the existing upload and analysis workflow. React now displays concise server errors instead of exposing backend tracebacks.

## Removed

- Removed the obsolete Hugging Face README and backend submodule reference.

## Excluded From This Branch

- The local `.gitignore` and `DOCKERFILE` modifications, untracked `examples/`, installed agent skills, Graphify output, and `skills-lock.json` are outside the UI change and remain unstaged.