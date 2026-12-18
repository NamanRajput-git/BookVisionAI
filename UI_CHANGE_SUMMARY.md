# Changes Since Stable Baseline

Baseline: `origin/main` at `b6d9aee`.

## Added

- Added BookVision preview screenshots and embedded them in the project documentation.
- Added shared LLM initialization in `tools/llm.py` and refactored prompt generation and summarization around the updated LangChain workflow.
- Added a responsive editorial-style Streamlit interface for entering book details, uploading a page, and reviewing generated imagery and analysis.

## Changed

- Refactored the page-processing agent and backend to use the updated LangChain flow and cleaner JSON response parsing.
- Corrected model references, exposed evaluation metrics in the application, and cleaned up dependency declarations.
- Updated the README with current setup, usage, screenshots, and project details; corrected image links and removed duplicate copy.
- Restyled the frontend with a responsive layout, clearer input and result sections, refined typography, and consistent focus and hover states while retaining the existing upload and analysis workflow.

## Removed

- Removed the obsolete Hugging Face README and backend submodule reference.

## Excluded From This Branch

- The local `.gitignore` and `DOCKERFILE` modifications, untracked `examples/`, installed agent skills, Graphify output, and `skills-lock.json` are outside the UI change and remain unstaged.