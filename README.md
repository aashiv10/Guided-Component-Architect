Guided Component Architect

--Overview

Guided Component Architect is an agentic code-generation system that transforms natural language descriptions into validated Angular standalone components while strictly adhering to a predefined design system.

The system demonstrates structured LLM usage, automated validation, a self-correction loop, multi-turn editing, and full-stack integration.

--Objective

The goal of this project is to build a guided generation pipeline that:

Converts natural language prompts into Angular components

Enforces a strict JSON-based design system

Automatically validates generated code

Applies a self-correction loop if validation fails

Supports multi-turn editing via session memory

Provides live Angular preview

Allows exporting the generated component

--Architecture

The system follows an Agentic Loop Architecture:

User provides a prompt.

The LLM generates an Angular standalone component.

--The Validator checks:

Required Angular structure

Use of approved design tokens

Syntax integrity

--If validation fails:

Errors are recorded

The LLM is re-prompted with correction context.

--The loop continues until:

The output is valid, or

max_attempts is reached.

This ensures structured, safe, and deterministic generation.

Design System Enforcement

--The system enforces a predefined design system stored in design_system.json, including:

Primary color

Surface color

Text color

Border radius

Font family

Generated code must use these tokens. Arbitrary styles are rejected by the validator.

--Backend (FastAPI)

Endpoints:

POST /generate
Generates a new Angular component and returns:

valid

attempts

errors_by_attempt

component_code

session_id

POST /edit
Applies multi-turn modification to an existing component. Requires session_id.

POST /export
Exports the generated component as generated.component.ts.

GET /health
Health check endpoint.

Validation Logic

--The validation layer checks:

Presence of @Component decorator

Standalone configuration

Required template and styles sections

Use of approved design tokens

Absence of unsafe or arbitrary styles

If validation fails, the agentic loop automatically retries generation.

Multi-Turn Editing

Each generation returns a session_id.

--Subsequent edits:

Retrieve stored session state

Append user instruction

Regenerate component

Re-validate

This enables conversational UI evolution.

Frontend (Next.js)

--The frontend provides:

Prompt input

Multi-turn edit support

Live Angular preview via StackBlitz

Generated code viewer

Export integration

How To Run

--Backend:

pip install -r requirements.txt
python -m uvicorn app.main:app --reload

Access API docs at:
http://127.0.0.1:8000/docs

--Frontend:

cd web
npm install
npm run dev

Access UI at:
http://localhost:3000

--Conclusion

This project demonstrates a structured agentic architecture combining LLM generation, automated validation, self-correction, strict design system enforcement, and full-stack integration. It simulates a simplified AI-powered UI builder platform.