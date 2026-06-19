from agents.memory_agent import (
    save_topic,
    get_topic
)


def build_query(
    session_id,
    message
):

    previous_topic = get_topic(
        session_id
    )

    follow_up_words = [
        "who",
        "what",
        "when",
        "where",
        "why",
        "how",
        "ceo",
        "founder"
    ]

    lower_msg = message.lower()

    is_follow_up = any(
        word in lower_msg
        for word in follow_up_words
    )

    if previous_topic and is_follow_up:

        query = (
            message
            + " of "
            + previous_topic
        )

    else:

        query = message

        save_topic(
            session_id,
            message
        )

    return query