def answer(question, is_private, ask_local, ask_cloud):
    if is_private:
        try:
            return ask_local(question)
        except Exception:
            return ask_cloud(question)
    return ask_cloud(question)
