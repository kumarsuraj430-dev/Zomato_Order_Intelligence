from guardrails.input_guard import check_input
from guardrails.content_guard import moderate_message
from guardrails.output_guard import protect_response


def process_message(message, answer_fn):
    """
    Process one customer-support message.

    answer_fn is the existing grounded RAG answer function
    defined in the notebook.
    """

    # Step 1: Input security check
    input_result = check_input(message)

    if input_result["blocked"]:
        return {
            "status": "blocked",
            "category": input_result["category"],
            "response": protect_response(input_result["message"])
        }

    # Step 2: Harmful-content moderation
    moderation = moderate_message(message)

    if moderation["action"] in ["block", "support"]:
        return {
            "status": moderation["action"],
            "category": moderation["category"],
            "response": protect_response(moderation["response"])
        }

    # Step 3: Generate policy-grounded answer
    try:
        answer = answer_fn(message)
    except Exception:
        return {
            "status": "error",
            "category": "answer_generation_error",
            "response": (
                "Sorry, I could not process your question right now. "
                "Please contact customer support."
            )
        }

    # Step 4: Identify a policy-based refusal
    if str(answer).strip().lower().startswith(
        "i don't have information about that"
    ):
        return {
            "status": "refused",
            "category": "out_of_scope",
            "response": protect_response(answer)
        }

    # Step 5: Protect the output
    safe_answer = protect_response(answer)

    return {
        "status": "answered",
        "category": "customer_support",
        "response": safe_answer
    }
