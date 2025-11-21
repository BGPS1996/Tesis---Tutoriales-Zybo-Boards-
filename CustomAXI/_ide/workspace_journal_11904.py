# 2025-11-20T14:44:40.736397600
import vitis

client = vitis.create_client()
client.set_workspace(path="CustomAXI")

advanced_options = client.create_advanced_options_dict(dt_overlay="0")

platform = client.create_platform_component(name = "CustomAXIvitis",hw_design = "$COMPONENT_LOCATION/../customAXI_wrapper.xsa",os = "standalone",cpu = "ps7_cortexa9_0",domain_name = "standalone_ps7_cortexa9_0",generate_dtb = False,advanced_options = advanced_options,compiler = "gcc")

vitis.dispose()

