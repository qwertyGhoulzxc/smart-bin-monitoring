import { Body, Controller, Post } from '@nestjs/common';

@Controller('sensor')
export class SensorController {
  @Post('update-sensor-data')
  // eslint-disable-next-line @typescript-eslint/require-await
  public async updateData(@Body() dto: any) {
    console.log(JSON.stringify(dto, null, 2));
    //  body	{
    //   "id": "ESP32_58bf258231fc",
    //   "temperature": 26,
    //   "distance": 250,
    //   "location": {
    //     "lat": 53.123456,
    //     "lon": 18.987654
    //   }
    // }
  }
}
