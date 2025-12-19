import { Type } from 'class-transformer';
import {
  IsInt,
  IsNotEmpty,
  IsOptional,
  IsString,
  Max,
  Min,
  ValidateNested,
} from 'class-validator';
import { LocationDto } from './location.dto';

export class SensorDto {
  @IsNotEmpty()
  @IsString()
  id: string;

  @IsOptional()
  @IsInt()
  temperature: number | null;

  @IsOptional()
  @IsInt()
  @Max(100)
  @Min(0)
  fillPercentage: number | null;

  @ValidateNested()
  @Type(() => LocationDto)
  location: LocationDto;
}
