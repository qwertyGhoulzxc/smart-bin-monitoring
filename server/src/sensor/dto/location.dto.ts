import { IsNotIn, IsNumber } from 'class-validator';

export class LocationDto {
  @IsNumber()
  @IsNotIn([Number.isInteger])
  lat: number;

  @IsNumber()
  @IsNotIn([Number.isInteger])
  lon: number;
}
