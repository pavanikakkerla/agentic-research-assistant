conversation_memory = {}


def save_topic(session_id, topic):

    conversation_memory[session_id] = {
        "last_topic": topic
    }


def get_topic(session_id):

    if session_id in conversation_memory:

        return conversation_memory[
            session_id
        ]["last_topic"]

    return None