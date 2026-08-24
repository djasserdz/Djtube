import pika
import os

connection = None
channel = None

def get_channel():
    global connection, channel
    if connection is None or connection.is_closed:
        try:
            connection = pika.BlockingConnection(
                pika.ConnectionParameters(
                    host=os.getenv("RABBITMQ_HOST", "rabbitmq"),
                    port=int(os.getenv("RABBITMQ_PORT", 5672)),
                    credentials=pika.PlainCredentials(
                        os.getenv("RABBITMQ_USER", "djasser"),
                        os.getenv("RABBITMQ_PASSWORD", "djasser")
                    )
                )
            )
            channel = connection.channel()
            channel.queue_declare(
                queue="video_processing",
                durable=True
            )
        except Exception as e:
            print(f"Failed to connect to RabbitMQ: {e}")
            return None
    return channel
