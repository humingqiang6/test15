#include "MyPlayerController.h"

void AMyPlayerController::MoveForward(float Value)
{
	// Add functionality for moving forward
	// Example: GetPawn()->AddMovementInput(GetPawn()->GetActorForwardVector(), Value);
}

void AMyPlayerController::MoveRight(float Value)
{
	// Add functionality for moving right
	// Example: GetPawn()->AddMovementInput(GetPawn()->GetActorRightVector(), Value);
}

void AMyPlayerController::Jump()
{
	// Add functionality for jumping
	// Example: GetPawn()->Jump();
}

void AMyPlayerController::BeginPlay()
{
	Super::BeginPlay();
}

void AMyPlayerController::Tick(float DeltaTime)
{
	Super::Tick(DeltaTime);
}

void AMyPlayerController::SetupPlayerInputComponent(UInputComponent* PlayerInputComponent)
{
	Super::SetupPlayerInputComponent(PlayerInputComponent);

	// Bind axis mappings
	PlayerInputComponent->BindAxis("MoveForward", this, &AMyPlayerController::MoveForward);
	PlayerInputComponent->BindAxis("MoveRight", this, &AMyPlayerController::MoveRight);

	// Bind action mappings
	PlayerInputComponent->BindAction("Jump", IE_Pressed, this, &AMyPlayerController::Jump);
}