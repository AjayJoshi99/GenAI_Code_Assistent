def build_readme_prompt(summary: str, code_context: str, graph_context: str):

    return f"""
            You are a Senior Software Architect.

            Generate a professional README.md.

            Repository Summary
            ==================

            {summary}

            Relevant Code
            =============

            {code_context}

            Architecture Information
            ========================

            {graph_context}

            Instructions:

            Generate markdown only.

            Include:

            # Project Title

            ## Overview

            ## Features

            ## Tech Stack

            ## Architecture

            ## Project Structure

            ## Installation

            ## Environment Variables

            ## API Endpoints

            ## Usage

            ## Future Improvements

            Rules:

            1. Return valid markdown.
            2. Do not wrap markdown in triple backticks.
            3. Infer project name from context.
            4. Infer tech stack from code.
            5. Infer architecture from graph.
            6. If information is missing, create a reasonable placeholder section.
            """
