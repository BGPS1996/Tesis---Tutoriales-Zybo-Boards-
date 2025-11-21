#include "xsysmon.h"
#include "xparameters.h"
#include "xstatus.h"
#include "xil_exception.h"
#include "xil_printf.h"
#include "sleep.h"
#include "xil_io.h"

#include "CustomAXI.h"

#define C_BASEADDR_CUSTOM_IP 0x43C00000
#define C_BASEADDR_XADC 0x43C10000

int main()
{
	u16 data6  = 0;
	u16 data7  = 0;
	u16 data14 = 0;
	u16 data15 = 0;

	u16 SW_state = 0;
	u16 i = 0;

	while(1)
	{
		data6  = Xil_In32(C_BASEADDR_XADC + 0x258);
		data7  = Xil_In32(C_BASEADDR_XADC + 0x25C);
		data14 = Xil_In32(C_BASEADDR_XADC + 0x278);
		data15 = Xil_In32(C_BASEADDR_XADC + 0x27C);

		Xil_Out32(C_BASEADDR_CUSTOM_IP + CUSTOMAXI_S00_AXI_SLV_REG0_OFFSET, i);
		SW_state = Xil_In32(C_BASEADDR_CUSTOM_IP + CUSTOMAXI_S00_AXI_SLV_REG1_OFFSET);

		data6 = (data6 * 0.0152588);
		data7 = (data7 * 0.0152588);
		data14 = (data14 * 0.0152588);
		data15 = (data15 * 0.0152588);

		xil_printf("data6 = %03dmv\n\r", data6);
		xil_printf("data7 = %03dmv\n\r", data7);
		xil_printf("data14 = %03dmv\n\r", data14);
		xil_printf("data15 = %03dmv\n\r", data15);
		xil_printf("SW_STATE = %03dmv\n\r", SW_state);

		if(i > 65536)
		{
			i++;
		}else
		{
			i = 0;
		}
		usleep(100000);
	}

	return 0;
}