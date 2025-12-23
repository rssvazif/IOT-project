import os
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

url = os.getenv("URL_SUPABASE")
key = os.getenv("KEY_SUPABASE")
supabase = create_client(url, key)


async def getCommands():
    response = (
        supabase.table("command_log_iot")
        .select("*")
        .execute()
    )
    return response.data[-1]

async def insertCommand(data):
  response = supabase.table("command_log_iot").insert(data).execute()
  print(response)
