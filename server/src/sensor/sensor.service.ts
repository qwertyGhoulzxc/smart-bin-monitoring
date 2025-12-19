import { BadRequestException, Injectable } from '@nestjs/common';
import { PrismaService } from 'src/prisma/prisma.service';
import { SensorDto } from './dto';

@Injectable()
export class SensorService {
  constructor(private readonly prismaService: PrismaService) {}

  public async listSensors() {
    const sensors = await this.prismaService.sensor.findMany({
      select: {
        id: true,
        temperature: true,
        updatedAt: true,
        fillPercentage: true,
        location: {
          select: {
            lat: true,
            lon: true,
          },
        },
      },
    });
    return sensors;
  }

  public async save_sensor_condition(dto: SensorDto) {
    console.log(JSON.stringify(dto, null, 2));
    const {
      id,
      fillPercentage,
      location: { lat, lon },
      temperature,
    } = dto;
    const sensor = await this.prismaService.sensor.upsert({
      where: { id },
      create: {
        id,
        fillPercentage,
        temperature,
        location: {
          connectOrCreate: {
            where: { sensorId: id },
            create: { lat, lon },
          },
        },
      },
      update: {
        fillPercentage,
        temperature,
        location: {
          connectOrCreate: {
            where: { sensorId: id },
            create: { lat, lon },
          },
        },
      },
    });
    if (!sensor) {
      throw new BadRequestException('Failed to create or update the sensor');
    }
  }
}
