import { Body, Controller, Get, Post } from '@nestjs/common';
import { SensorDto } from './dto';
import { SensorService } from './sensor.service';

@Controller('sensor')
export class SensorController {
  constructor(private readonly sensorService: SensorService) {}

  @Post('update-sensor-data')
  public async updateData(@Body() dto: SensorDto) {
    await this.sensorService.save_sensor_condition(dto);
  }

  @Get('list-sensors')
  public async listUserSensors() {
    return this.sensorService.listSensors();
  }
}
