# 2025-11-17T17:55:04.274155500
import vitis

client = vitis.create_client()
client.set_workspace(path="CustomAXI")

comp = client.create_hls_component(name = "hls_component",cfg_file = ["hls_config.cfg"],template = "empty_hls_component")

vitis.dispose()

