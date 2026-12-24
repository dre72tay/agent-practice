```
def answer(question, is_private, ask_local, ask_cloud):
    if is_private is False:
        return ask_cloud(question)
    return ask_local(question)
```
