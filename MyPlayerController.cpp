// Fill out your copyright notice in the Description page of Project Settings.

#include "MyPlayerController.h"


AMyPlayerController::AMyPlayerController()
{
	// Set this pawn to call Tick() every frame.  You can turn this off to improve performance if you don't need it.
	PrimaryActorTick.bCanEverTick = true;
}

void AMyPlayerController::SetupPlayerInputComponent(class UInputComponent* PlayerInputComponent)
{
	Super::SetupPlayerInputComponent(PlayerInputComponent);

	// Bind movement events
	PlayerInputComponent->BindAxis("MoveForward", this, &AMyPlayerController::MoveForward);
	PlayerInputComponent->BindAxis("MoveRight", this, &AMyPlayerController::MoveRight);

	// Bind action events
	PlayerInputComponent->BindAction("Jump", IE_Pressed, this, &AMyPlayerController::Jump);
	PlayerInputComponent->BindAction("Fire", IE_Pressed, this, &AMyPlayerController::Shoot);
}

void AMyPlayerController::MoveForward(float Value)
{
	// Add movement logic here
	if (Value != 0.0f)
	{
		// Find the rotation of the controller and use it to determine the direction to move
		FRotator Rotation = GetControlRotation();
		FRotator YawRotation(0, Rotation.Yaw, 0);

		// Get the forward vector
		FVector Direction = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::X);
		AddMovementInput(Direction, Value);
	}
}

void AMyPlayerController::MoveRight(float Value)
{
	// Add movement logic here
	if (Value != 0.0f)
	{
		// Find the rotation of the controller and use it to determine the direction to move
		FRotator Rotation = GetControlRotation();
		FRotator YawRotation(0, Rotation.Yaw, 0);

		// Get the right vector 
		FVector Direction = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::Y);
		AddMovementInput(Direction, Value);
	}
}

void AMyPlayerController::Jump()
{
	// Add jump logic here
	UE_LOG(LogTemp, Log, TEXT("Jump input received!"));
}

void AMyPlayerController::Shoot()
{
	// Add shoot logic here
	UE_LOG(LogTemp, Log, TEXT("Fire input received!"));
}