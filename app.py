from fasthtml.common import *
from monsterui.all import *
from typing import Literal
from mistletoe import markdown
from mistletoe.html_renderer import HTMLRenderer

from test.test_api import Chat

theme = Theme.orange.headers(mode='auto', daisy=True, font=ThemeFont.sm)
hdrs = (
    theme,
    Meta(name='viewport', content='width=device-width, initial-scale=1.0'),
    Meta(name='description', content=' My Website'),
    Script(type="module", src="https://cdn.jsdelivr.net/npm/zero-md@3?register"),
    
)

app, rt = fast_app(hdrs=(hdrs))

chat = Chat()
is_new_session = True

# ============ Session Management Condition Function ============
def should_use_new_chat() -> bool:
    """
    Condition function to determine if we should start a new chat session.
    Returns True if a new session should be started, False to continue existing session.
    """
    global is_new_session
    return is_new_session

def reset_chat_session():
    """Reset the chat session to start fresh."""
    global is_new_session
    is_new_session = True

def get_chat_response(requirement: str) -> str:
    """
    Unified function to get chat response based on session state.
    
    Args:
        requirement: User's input message
        
    Returns:
        tuple: (response_text, is_new_session_flag)
    """
    global is_new_session
    
    if should_use_new_chat():
        # Start a brand new chat session
        response = chat.new_chat(requirement)
        is_new_session = False  # Mark that we've started the session
        return response
    else:
        # Continue with existing chat session
        response, history = chat.same_chat(requirement)
        return response

# ============ End Session Management ============

def chat_input():
    """Renders the chat input field."""
    return LabelInput('',
        placeholder='Add Requirement',
        name='requirement',
        cls='peer-focus-visible:input-primary w-full',
        hx_swap='beforeend',
    )

def chat_message(requirement: str, who: Literal['user', 'agent']):
    chat_class = 'chat-end'
    match who:
        case 'user':
            bubble_class = 'chat-bubble-primary'
            chat_header = 'You'
        
        case _:
            bubble_class = 'chat-bubble-secondary w-full'
            chat_header = 'Agent'
            chat_class = 'chat-start'
    
    return Div(cls=f'chat {chat_class}')(
        Div(chat_header, cls='chat-header'),
        Div(requirement, cls=f'chat-bubble {bubble_class}'),
    )
    

def ai_route(rt):
    @rt('/')
    def get():
        chat_history = Div(id='chatlist', cls='h-screen overflow-y-auto pb-24 px-4')
        
        new_chat_link = Button(
            'New Session',
            hx_post='/new_chat',
            hx_swap='true',
            hx_target='#chatlist',
            cls=ButtonT.xl
        )
        
        input_area = Form(
                Group(
                    DivCentered(Loading(LoadingT.bars, htmx_indicator=True, id="loading")),
                    
                    DivCentered(chat_input(), 
                      Br(),
                      Button('Send', cls=ButtonT.primary, hx_indicator='#loading'))
                    ),
            hx_post='/result',
            hx_target='#chatlist',
            hx_swap='beforeend',
        )
        header = Nav(new_chat_link, cls=NavT.primary)

        page = Div(cls='h-screen flex flex-col')(
            header,
            chat_history,
            Br(),
            input_area
        )

        return Div(page)
    
    
    @rt('/result')
    def post(requirement: str):
        """Handle chat message and return response based on session state."""
        response = get_chat_response(requirement)
        
        show_result = chat_message(
            Safe(apply_classes(markdown(response, renderer=HTMLRenderer))),
            'agent'
        )

        return (
            chat_message(requirement, 'user'),
            show_result,
        )
        
    @rt('/new_chat')
    def new_chat_session():
        """Reset chat session and start fresh."""
        reset_chat_session()
        # Clear the chat history and show notification
        return Div(
            Div("✨ New chat session started. Ready for fresh conversation!", 
                cls="text-green-500 font-semibold p-4 text-center")
        ) 
        
ai_route(rt)

serve(host='0.0.0.0', port=5001, reload=False)
