from nltk.chat.util import Chat, reflections

pairs = [
    [r"hello|hi|hey", ["Hello! Welcome to our canteen."]],
    [r"(.*)pizza(.*)", ["Pizza costs 120."]],
    [r"(.*)time(.*)", ["The canteen is open 8 AM to 12 PM."]],
    [r"(.*)menu(.*)", ["Today's menu includes pizza and coffee."]],

    # Generic fallback
    [r"(.*)", ["You mentioned %1"]]
]

custom_reflections = reflections.copy()

custom_reflections.update({
    "we": "you all",
    "ours": "yours",
    "us": "you",
    "are you": "am I",
    "can I": "can you"
})

chatbot = Chat(pairs, custom_reflections)
chatbot.converse()