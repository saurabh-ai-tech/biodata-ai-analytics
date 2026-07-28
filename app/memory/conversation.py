class ConversationManager:

    def build_history(self, messages):

        history = []

        for message in messages:

            history.append(
                {
                    "role": message.type,
                    "content": message.content,
                }
            )

        return history


conversation_manager = ConversationManager()