import json
import os
from dotenv import load_dotenv


from models import LeadInput
from merge_engine import merge_findings
from prompts import INTENT_EXTRACTION_PROMPT, CUSTOMER_REPLY_PROMPT


from groq import Groq

from merge_engine import merge_findings, compute_confidence
from ddr_builder import build_ddr



# setup

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))


# helpers

def load_input():
    with open("sample_input.json", "r") as f:
        return LeadInput(**json.load(f))


def extract_intent(message: str):

    prompt = INTENT_EXTRACTION_PROMPT.format(message=message)

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": "You are a strict JSON generator."},
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    content = response.choices[0].message.content
    return json.loads(content)


def generate_customer_reply(context: dict):

    prompt = CUSTOMER_REPLY_PROMPT.format(
        context=json.dumps(context, indent=2)
    )

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": "You are a professional home repair support assistant."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.3
    )

    return response.choices[0].message.content


# pipeline

def main():

    # load input
    data = load_input()

    # extract intent & category
    intent = extract_intent(data.customer_message)

    # merge inspection + thermal with intent
    merged = merge_findings(
        intent=intent,
        inspection=data.inspection_data,
        thermal=data.thermal_data
    )

    # build context for reply
    context = {
        "intent": intent,
        "merged_findings": merged
    }

    # generate customer reply
    reply = generate_customer_reply(context)

    #  output
    print("\n CUSTOMER REPLY \n")
    print(reply)

    print("\n-DDR \n")
    ddr = build_ddr(intent, merged)
    print(json.dumps(ddr, indent=2))


# entry

if __name__ == "__main__":
    main()
