import logging
import arxiv
from pydantic import ValidationError
from schemas.model import PaperMetadata

logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s')

def discover_papers(topics: list[str], max_results: int = 10) -> list[PaperMetadata]:
    """
    Discover papers on arXiv based on given topics.

    Args:
        topics (list[str]): A list of topics to search for.
        max_results (int): Maximum number of results to return.

    Returns:
        list[PaperMetadata]: Validated paper records.
    """
    if not topics:
        raise ValueError("topics list cannot be empty")

    query = ' OR '.join(f'all:"{topic}"' for topic in topics)
    logging.info(f"Querying arXiv for topics={topics}, max_results={max_results}")

    try:
        client = arxiv.Client()
        search = arxiv.Search(query=query, max_results=max_results, sort_by=arxiv.SortCriterion.SubmittedDate)
        results = list(client.results(search))
    except Exception as e:
        logging.error(f"arXiv query failed: {e}")
        return []

    logging.info(f"arXiv returned {len(results)} raw results")

    papers = []
    for result in results:
        try:
            paper = PaperMetadata(
                title=result.title,
                authors=[author.name for author in result.authors],
                abstract=result.summary,
                published=result.published.isoformat(),
                url=result.entry_id
            )
            papers.append(paper)
        except ValidationError as e:
            logging.warning(f"Skipping malformed paper '{result.title}': {e}")
            continue

    logging.info(f"Successfully parsed {len(papers)} papers, skipped {len(results) - len(papers)}")
    return papers


if __name__ == "__main__":
    print(discover_papers(['agentic AI'], max_results=15))