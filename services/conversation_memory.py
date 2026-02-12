from ferreteria_backend.services.conversation_state import ConversationState

class ConversationMemory:
    """
    Memoria conversacional ligera por conversación
    """

    @staticmethod
    def get_state(conversation_id: str):
        return ConversationState.get(conversation_id)

    @staticmethod
    def update_state(conversation_id: str, **kwargs):
        ConversationState.update(conversation_id, **kwargs)

    @staticmethod
    def reset(conversation_id: str):
        ConversationState.reset(conversation_id)
