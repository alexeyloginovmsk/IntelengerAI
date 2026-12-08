import config

from gigachat import GigaChat
from gigachat.models import (
    ChatCompletionRequest,
    ChatMessage,
    ChatTool,
    ChatToolConfig
)


# AI Client Configuration

def create_client():
    return GigaChat(
        credentials=config.Authorization_key,
        scope=config.Scope,
        model="GigaChat-3-Lightning",
        verify_ssl_certs=False,
        timeout=180
    )



# Text Generation

def ask_ai(prompt):
    with create_client() as client:
        response = client.chat.create(prompt)

        return response.messages[0].content[0].text



# Image Generation

def generate_image(prompt):

    request = ChatCompletionRequest(
        messages=[
            ChatMessage(
                role="user",
                content=prompt
            )
        ],
        tools=[
            ChatTool(image_generate={})
        ],
        tool_config=ChatToolConfig(
            mode="forced",
            tool_name="image_generate"
        )
    )

    with create_client() as client:
        response = client.chat.create(request)

        for message in response.messages:
            for part in message.content or []:
                for file in part.files or []:
                    if file.id_: return file.id_

    raise RuntimeError("Изображение не получено")


def save_image(file_id, output_path="generated_image.jpg"):
    with create_client() as client:
        image_bytes = client.get_image(file_id=file_id)

        with open(output_path, "wb") as file:
            file.write(image_bytes)

    return output_path