import reflex as rx
import reflex_enterprise as rxe

config = rxe.Config(use_single_port=True, app_name="app", plugins=[rx.plugins.TailwindV3Plugin()])
