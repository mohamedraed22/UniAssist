
import os
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()


class WebSearch:

    def __init__(self):

        api_key = os.getenv("TAVILY_API_KEY")

        if not api_key:
            raise ValueError(
                "TAVILY_API_KEY introuvable dans le fichier .env"
            )

        self.client = TavilyClient(api_key=api_key)

    def search(self, question):

        try:
            response = self.client.search(
                query=question,
                search_depth="advanced",
                max_results=5,
                include_answer=True
            )

            results = []

            for item in response.get("results", []):
                results.append({
                    "title": item.get("title"),
                    "url": item.get("url"),
                    "content": item.get("content"),
                    "score": item.get("score")
                })

            return {
                "success": True,
                "question": question,
                "answer": response.get("answer"),
                "results": results
            }

        except Exception as error:
            return {
                "success": False,
                "question": question,
                "error": str(error)
            }


if __name__ == "__main__":

    web = WebSearch()

    question = "Quelles sont les certifications récentes en intelligence artificielle ?"

    response = web.search(question)

    if response["success"]:

        print("\nREPONSE :")
        print(response["answer"])

        print("\nSOURCES WEB :")

        for result in response["results"]:
            print("\nTitre :", result["title"])
            print("URL :", result["url"])
            print("Contenu :", result["content"])

    else:
        print("\nERREUR :", response["error"])
