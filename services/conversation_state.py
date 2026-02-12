class ConversationState:
    """
    Estado conversacional por conversation_id
    """

    _states = {}

    @classmethod
    def get(cls, conversation_id: str):
        if conversation_id not in cls._states:
            cls._states[conversation_id] = {
                "stage": "START",
                "intent": None,
                "filters": {},
                "last_brand": None,
                "last_products": []
            }
        return cls._states[conversation_id]

    @classmethod
    def update(cls, conversation_id: str, **kwargs):
        state = cls.get(conversation_id)
        state.update(kwargs)

    @classmethod
    def reset(cls, conversation_id: str):
        cls._states.pop(conversation_id, None)
