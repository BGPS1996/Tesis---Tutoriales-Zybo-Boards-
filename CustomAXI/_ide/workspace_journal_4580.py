# 2025-11-20T14:59:38.932669
import vitis

client = vitis.create_client()
client.set_workspace(path="CustomAXI")

advanced_options = client.create_advanced_options_dict(dt_overlay="0")

platform = client.create_platform_component(name = "CustomAXIvitisv2",hw_design = "$COMPONENT_LOCATION/../customAXI_wrapper.xsa",os = "standalone",cpu = "ps7_cortexa9_0",domain_name = "standalone_ps7_cortexa9_0",generate_dtb = False,advanced_options = advanced_options,compiler = "gcc")

client.delete_component(name="hls_component")

client.delete_component(name="CustomAXIvitis")

client.delete_component(name="componentName")

comp = client.create_app_component(name="CustomAXIaplicationvitis",platform = "$COMPONENT_LOCATION/../CustomAXIvitisv2/export/CustomAXIvitisv2/CustomAXIvitisv2.xpfm",domain = "standalone_ps7_cortexa9_0")

comp = client.get_component(name="CustomAXIaplicationvitis")
status = comp.import_files(from_loc="$COMPONENT_LOCATION/../../ip_repo/CustomAXI_2_0/drivers/CustomAXI_v1_0/src", files=["CustomAXI.c", "CustomAXI.h", "CustomAXI_selftest.c", "Makefile"], dest_dir_in_cmp = "CustomAXIaplicationvitis")

vitis.dispose()

