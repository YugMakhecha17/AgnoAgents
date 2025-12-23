from typing import List

from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.team.team import Team
from agno.tools.hackernews import HackerNewsTools
from agno.tools.newspaper4k import Newspaper4kTools
from pydantic import BaseModel, Field


class Article(BaseModel):
    title: str = Field(..., description="The title of the article")
    summary: str = Field(..., description="A summary of the article")
    reference_links: List[str] = Field(
        ..., description="A list of reference links to the article"
    )


hn_researcher = Agent(
    name="HackerNews Researcher",
    model=OpenAIChat("gpt-5-mini"),
    role="Gets top stories from hackernews.",
    tools=[HackerNewsTools()],
)

article_reader = Agent(
    name="Article Reader",
    model=OpenAIChat("gpt-5-mini"),
    role="Reads articles from URLs.",
    tools=[Newspaper4kTools()],
)


hn_team = Team(
    name="HackerNews Team",
    model=OpenAIChat("gpt-5-mini"),
    members=[hn_researcher, article_reader],
    instructions = [
    "Begin by searching Hacker News for stories that directly relate to the user’s question or topic of interest.",
    "Filter the results to select the most relevant, credible, and recent stories, prioritizing those with high engagement or expert discussion.",
    "Provide the article reader with the direct links to each selected story so the original content can be reviewed in full.",
    "Important: all referenced stories must include accessible links; do not proceed without supplying these links to the article reader.",
    "Instruct the article reader to read and extract the key ideas, technical details, and notable discussions from each linked article.",
    "Next, ask the web searcher to independently search the web for each story to gather additional context, background information, updates, or contrasting viewpoints.",
    "Compare and validate information gathered from Hacker News and web searches to ensure accuracy and completeness.",
    "Finally, synthesize all collected insights into a well-structured, thoughtful, and engaging summary that clearly addresses the user’s request and highlights key takeaways.",
],
    output_schema=Article,
    add_member_tools_to_context=False,
    markdown=True,
    show_members_responses=True,
)


hn_team.print_response(
    input="Write an article about the top 2 stories on hackernews", stream=True
)