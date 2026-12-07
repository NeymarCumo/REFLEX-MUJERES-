import reflex as rx

config = rx.Config(
    app_name="mujeres",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.RadixThemesPlugin(theme=rx.theme(appearance="light", accent_color="purple")),
    ],
)
