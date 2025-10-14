// Copyright Epic Games, Inc. All Rights Reserved.

#include "MyPlayerController.h"
#include "Engine/World.h"


void AMyPlayerController::SetupInputComponent()
{
    Super::SetupInputComponent();

    if (InputComponent)
    {
        InputComponent->BindAxis("MoveForward", this, &AMyPlayerController::MoveForward);
        InputComponent->BindAxis("MoveRight", this, &AMyPlayerController::MoveRight);
        InputComponent->BindAction("Jump", IE_Pressed, this, &AMyPlayerController::Jump);
        InputComponent->BindAction("Jump", IE_Released, this, &AMyPlayerController::StopJumping);
    }
}

void AMyPlayerController::MoveForward(float Value)
{
    if (Value != 0.0f)
    {
        AddMovementInput(GetActorForwardVector(), Value);
    }
}

void AMyPlayerController::MoveRight(float Value)
{
    if (Value != 0.0f)
    {
        AddMovementInput(GetActorRightVector(), Value);
    }
}

void AMyPlayerController::Jump()
{
    // Placeholder for jump logic
}

void AMyPlayerController::StopJumping()
{
    // Placeholder for stop jumping logic
}