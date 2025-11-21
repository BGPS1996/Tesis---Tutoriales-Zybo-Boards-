# 2025-11-19T15:32:38.086269
import vitis

client = vitis.create_client()
client.set_workspace(path="CustomAXI")

vitis.dispose()

