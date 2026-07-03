import asyncio
from run_agent import AIAgent


class HermesAgent:
    def __init__(self, model: str = "nvidia/nemotron-3-super"):
        # One AIAgent instance per HermesAgent — chat() handles the full
        # tool-calling loop internally and returns just the final string.
        self.agent = AIAgent(
            model="nvidia/nemotron-3-super-120b-a12b:free",
            quiet_mode=True,        # suppress CLI spinners/progress output
            skip_memory=True,       # stateless per Telegram message, for now
            skip_context_files=True,
            disabled_toolsets=["terminal", "browser"],  # no shell/web access yet
        )

    async def ask(self, message: str) -> str:
        # agent.chat() is synchronous — offload to a thread so it doesn't
        # block the Telegram polling event loop.
        return await asyncio.to_thread(self.agent.chat, message)