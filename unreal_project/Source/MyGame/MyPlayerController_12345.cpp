#include "MyPlayerController.h"
#include "GameFramework/Pawn.h"
#include "Camera/CameraComponent.h"
#include "GameFramework/CharacterMovementComponent.h"

void AMyPlayerController::MoveForward(float Value)
{
	if (Value != 0.0f)
	{
		// Find the owning pawn
		APawn* const MyPawn = GetPawn();
		if (MyPawn)
		{
			// Add movement input in the forward direction of the actor
			MyPawn->AddMovementInput(MyPawn->GetActorForwardVector(), Value);
		}
	}
}

void AMyPlayerController::MoveRight(float Value)
{
	if (Value != 0.0f)
	{
		// Find the owning pawn
		APawn* const MyPawn = GetPawn();
		if (MyPawn)
		{
			// Add movement input in the right direction of the actor
			MyPawn->AddMovementInput(MyPawn->GetActorRightVector(), Value);
		}
	}
}

void AMyPlayerController::LookUp(float Value)
{
	if (Value != 0.0f)
	{
		// Add camera/mouse look up/down input
		AddPitchInput(Value);
	}
}

void AMyPlayerController::Turn(float Value)
{
	if (Value != 0.0f)
	{
		// Add camera/mouse turn left/right input
		AddYawInput(Value);
	}
}

void AMyPlayerController::BeginPlay()
{
	Super::BeginPlay();
	// Initialization code can go here
}

void AMyPlayerController::Tick(float DeltaTime)
{
	Super::Tick(DeltaTime);
	// Per-frame logic can go here
}

void AMyPlayerController::SetupInputComponent()
{
	Super::SetupInputComponent();

	// Ensure the InputComponent is valid
	if (UInputComponent* PlayerInputComponent = Cast<UInputComponent>(InputComponent))
	{
		// Bind axis mappings
		PlayerInputComponent->BindAxis("MoveForward", this, &AMyPlayerController::MoveForward);
		PlayerInputComponent->BindAxis("MoveRight", this, &AMyPlayerController::MoveRight);
		PlayerInputComponent->BindAxis("LookUp", this, &AMyPlayerController::LookUp);
		PlayerInputComponent->BindAxis("Turn", this, &AMyPlayerController::Turn);
	}
}