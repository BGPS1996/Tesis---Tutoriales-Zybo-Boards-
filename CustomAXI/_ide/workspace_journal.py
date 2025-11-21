# 2025-11-20T15:29:47.218200700
import vitis

client = vitis.create_client()
client.set_workspace(path="CustomAXI")

platform = client.get_component(name="CustomAXIvitisv2")
status = platform.build()

comp = client.get_component(name="CustomAXIaplicationvitis")
comp.build()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

status = comp.clean()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

status = comp.clean()

vitis.dispose()

