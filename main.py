from dotenv import load_dotenv
import os
import sys



# Add src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

# Load environment variables from config directory
config_dir = os.path.join(os.path.dirname(__file__), 'config')
load_dotenv(os.path.join(config_dir, '.env'))

import asyncio
import src.openai_trottle
import parlant.sdk as p
import src.search_tool as search_tool
import src.counter_letters as counter_letters



async def create_paper_research_journey(agent: p.Agent):
    """Create a journey for paper research with topic clarification"""
    journey = await agent.create_journey(
        title="Paper Research",
        conditions=["The user asks about papers or research topics"],
        description="This journey guides users through finding relevant research papers.",
    )

    # Start: Ask for topic if not clear
    t1 = await journey.initial_state.transition_to(
        chat_state="What specific research topic are you interested in? (e.g., machine learning, NLP, computer vision)"
    )

    t2 = await t1.target.transition_to(
        condition="The user provides a specific topic", 
        tool_state=search_tool.search_papers,
        chat_state="Would you like me to suggest related research topics or provide more information about this area?"

    )

    t3 = await t2.target.transition_to(
        condition="User did not find all the needed information in the provided papers",
        chat_state="Provide more information without using search."
    )

    return journey


async def main():
    async with p.Server(port=8800, modules=["search_tool", "counter_letters"]) as server:
        agent = await server.create_agent(
            name="AI Research Agent",
            description="Assistant that searches PDFs and answers with citations."
        )

        await create_paper_research_journey(agent)

        await agent.create_guideline(
            condition="the user asks to count certain letters in a word or a phrase",
            action="use the counter_letters tool and provide the results",
            tools=[counter_letters.count_letters_tool]
        )


        await agent.create_guideline(
            condition="the user greets you",
            action="you tell him that you can help with research papers and documents",
        )

        await agent.create_guideline(
            condition="the user asks about papers or documents",
            action="use the search_papers tool to find relevant content and provide excerpts with source citations",
            tools=[search_tool.search_papers],   # <-- attach here
        )

        await agent.create_guideline(
            condition="the user asks a question that could be answered from research papers",
            action="use the search_papers tool first to find relevant information before responding",
            tools=[search_tool.search_papers],
        )

        await agent.create_guideline(
            condition="the user mentions topics like machine learning, AI, neural networks, or any technical research topic",
            action="use the search_papers tool to search for relevant papers and provide specific excerpts",
            tools=[search_tool.search_papers],
        )

        await agent.create_guideline(
            condition="the user mentions he needs more information on a research topic or paper after the search was conducted",
            action="provide AI-generated suggestions on related topics or papers",
        )


        print("🚀 Ready at http://localhost:8800")

    

if __name__ == "__main__":
    asyncio.run(main())
