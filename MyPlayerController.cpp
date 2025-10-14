// MyPlayerController.cpp
#include "MyPlayerController.h"
#include "Engine/World.h" // For GetWorld()


AMyPlayerController::AMyPlayerController()
{
	// Enable ticking for this component
	PrimaryActorTick.bCanEverTick = true;
}

void AMyPlayerController::BeginPlay()
{
	Super::BeginPlay();
	
	// This code runs when the player controller starts
	UE_LOG(LogTemp, Log, TEXT("MyPlayerController initialized!"));
}

void AMyPlayerController::SetupInputComponent()
{
	Super::SetupInputComponent();

	// Ensure the InputComponent is valid before binding
	if (InputComponent)
	{
		// Bind the "Jump" action
		InputComponent->BindAction("Jump", IE_Pressed, this, &AMyPlayerController::Jump);

		// Bind the "MoveForward" axis
		InputComponent->BindAxis("MoveForward", this, &AMyPlayerController::MoveForward);

		// Bind the "MoveRight" axis
		InputComponent->BindAxis("MoveRight", this, &AMyPlayerController::MoveRight);
	}
}

void AMyPlayerController::Tick(float DeltaTime)
{
	Super::Tick(DeltaTime);

	// Add any per-frame logic here
}

void AMyPlayerController::Jump()
{
	// Handle jump input
	UE_LOG(LogTemp, Log, TEXT("Jump input received!"));
	// Add jump logic here, e.g., get the possessed character and call its jump function
	// APawn* PossessedPawn = GetPawn();
	// if (ACharacter* Character = Cast<ACharacter>(PossessedPawn))
	// {
	//     Character->Jump();
	// }
}

void AMyPlayerController::MoveForward(float Value)
{
	// Handle forward/backward movement input
	if (Value != 0.0f)
	{
		// Add movement logic here, e.g., get the possessed pawn and apply movement
		// APawn* PossessedPawn = GetPawn();
		// if (PossessedPawn)
		// {
		//     FVector ForwardVector = PossessedPawn->GetActorForwardVector();
		//     AddMovementInput(ForwardVector, Value);
		// }
		UE_LOG(LogTemp, Log, TEXT("MoveForward input: %f"), Value);
	}
}

void AMyPlayerController::MoveRight(float Value)
{
	// Handle left/right movement input
	if (Value != 0.0f)
	{
		// Add movement logic here, e.g., get the possessed pawn and apply movement
		// APawn* PossessedPawn = GetPawn();
		// if (PossessedPawn)
		// {
		//     FVector RightVector = PossessedPawn->GetActorRightVector();
		//     AddMovementInput(RightVector, Value);
		// }
		UE_LOG(LogTemp, Log, TEXT("MoveRight input: %f"), Value);
	}
}