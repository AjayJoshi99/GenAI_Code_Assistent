from pathlib import Path

from utils.llm import client

class RepositorySummaryService:


    def generate_repo_summaries(self, chunks):

        summaries = []

        for file_path, file_chunks in chunks.items():

            print(f"Summarizing {file_path}")

            summary = self.generate_file_summary(
                file_path,
                file_chunks
            )

            summaries.append(
                f"""
                FILE: {file_path}

                {summary}
                """
            )

        return self.combined_summary("\n\n".join(summaries))


    def generate_file_summary(
        self,
        file_path: str,
        chunks
    ):

        code = "\n".join(
            chunk.page_content
            for chunk in chunks[:3]
        )

        prompt = f"""
        File: {file_path}

        Analyze this code and explain:

        1. Purpose of file
        2. Main classes/functions
        3. Responsibilities
        4. Important dependencies

        Code:

        {code}
        """

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "system",
                    "content": "You are a senior software architect."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.choices[0].message.content
    
    def combined_summary(self, summaries):

        prompt = f"""
        You are a senior software architect. 

        Given the following file summaries, generate an overall summary of the repository. 

        {summaries}
        """

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "system",
                    "content": "You are a senior software architect."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.choices[0].message.content