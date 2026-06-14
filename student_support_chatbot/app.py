from aiohttp import web
from botbuilder.core import BotFrameworkAdapter
from botbuilder.core import BotFrameworkAdapterSettings

from bots.student_bot import StudentBot
from config import PORT

from dotenv import load_dotenv

load_dotenv()

SETTINGS = BotFrameworkAdapterSettings("", "")
ADAPTER = BotFrameworkAdapter(SETTINGS)

BOT = StudentBot()


from aiohttp import web


from botbuilder.schema import Activity
import json


from botbuilder.schema import Activity
import json


async def messages(req):

    body = await req.json()

    activity = Activity().deserialize(body)

    auth_header = req.headers.get("Authorization", "")

    response = await ADAPTER.process_activity(
        activity,
        auth_header,
        BOT.on_turn,
    )

    if response:
        return web.json_response(
            data=response.body,
            status=response.status
        )

    return web.Response(status=201)


APP = web.Application()
APP.router.add_post("/api/messages", messages)

if __name__ == "__main__":
    web.run_app(APP, host="localhost", port=PORT)