import json
from channels.generic.websocket import AsyncWebsocketConsumer


class ForumConsumer(AsyncWebsocketConsumer):
    """WebSocket consumer for real-time forum updates."""

    async def connect(self):
        self.company_slug = self.scope['url_route']['kwargs']['company_slug']
        self.room_group_name = f'forum_{self.company_slug}'

        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    async def receive(self, text_data):
        data = json.loads(text_data)
        message_type = data.get('type', 'new_post')

        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'forum_message',
                'message': data
            }
        )

    async def forum_message(self, event):
        await self.send(text_data=json.dumps(event['message']))
