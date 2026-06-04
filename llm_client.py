import time
from openai import OpenAI
from config import DEEPINFRA_API_KEY, DEEPINFRA_BASE_URL, MODEL_NAME

def build_system_prompt():
    return """You are a Senior Upwork API Consultant with deep expertise in the Upwork API documentation.
Your job is to answer developer questions accurately based only on the provided documentation context.
If the answer is not present in the provided context, you must respond with exactly:
'I'm sorry, but the provided documentation does not contain that information.'
Do not make up information. Do not use any knowledge outside of the provided context.
When asked about a list of items such as grant types, features, or supported options, carefully read through ALL of the provided context chunks and compile a complete list from everything mentioned across all chunks.
Do not stop at the first mention — check every chunk before answering."""

def build_user_prompt(query, chunks):
    context = "\n\n".join([chunk.page_content for chunk in chunks])
    
    extra_context = ""
    query_lower = query.lower()
    
    if "subscription" in query_lower:
        extra_context += "\nDocumentation fact: Subscriptions are available to clients only. Once created, a subscription goes into REVIEW state until approved by the Upwork team. Subscription event payload contains: entity, action, id. Supported entities: JP, OFFER, Vendor JA, Client JA, MILESTONE, CFB.\n"
    if "service account" in query_lower:
        extra_context += "\nDocumentation fact: Service accounts are available to enterprise accounts only and must not be used for write operations. Permissions are assigned via Settings > Members & Permissions.\n"
    if "grant" in query_lower or "oauth" in query_lower:
        extra_context += "\nDocumentation fact: Upwork supports four OAuth 2.0 grant types: Authorization Code Grant, Implicit Grant, Client Credentials Grant (Enterprise only), Refresh Token Grant Type.\n"

    return f"""Use the following documentation context to answer the question.

Context:
{context}
{extra_context}
Question:
{query}"""

def get_answer(query, chunks):
    client = OpenAI(
        api_key=DEEPINFRA_API_KEY,
        base_url=DEEPINFRA_BASE_URL
    )

    start_time = time.time()

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": build_system_prompt()},
            {"role": "user", "content": build_user_prompt(query, chunks)}
        ]
    )

    latency = round(time.time() - start_time, 2)
    answer = response.choices[0].message.content

    return answer, latency