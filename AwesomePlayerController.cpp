// Fill me in with C++ code for an Unreal Engine player input class.

#pragma once

#include "CoreMinimal.h"
#include "GameFramework/PlayerController.h"
#include "AwesomePlayerController.generated.h"

/**
 * A custom Player Controller class to handle player input in a Unreal Engine game.
 * This class demonstrates the basic structure and common input handling patterns.
 */
UCLASS()
class AAwesomePlayerController : public APlayerController
{
	GENERATED_BODY()

public:
	AAwesomePlayerController();

	// Called when the game starts or when spawned
	virtual void BeginPlay() override;

	// Called every frame
	virtual void Tick(float DeltaTime) override;

	// Called to bind functionality to input
	virtual void SetupInputComponent() override;

protected:

	/** Handles input for moving forward/backward */
	void MoveForward(float Val);

	/** Handles input for moving right/left */
	void MoveRight(float Val);

	/** Handles the jump action */
	void Jump();

	/** Handles the fire action */
	void Fire();

private:
	/** Cached reference to the Pawn's movement component. */
	class UCharacterMovementComponent* CachedCharacterMovementComponent;

};

// Implementation file: AwesomePlayerController.cpp
#include "AwesomePlayerController.h"
#include "GameFramework/Character.h"
#include "GameFramework/CharacterMovementComponent.h"

AAwesomePlayerController::AAwesomePlayerController()
{
}

void AAwesomePlayerController::BeginPlay()
{
	Super::BeginPlay();
	
	// Cache the movement component for easier access later.
	if (APawn* MyPawn = GetPawn())
	{
		CachedCharacterMovementComponent = MyPawn->FindComponentByClass<UCharacterMovementComponent>();
	}
}

void AAwesomePlayerController::Tick(float DeltaTime)
{
	Super::Tick(DeltaTime);
}

void AAwesomePlayerController::SetupInputComponent()
{
	// Set up gameplay key bindings.
	Super::SetupInputComponent();

	check(InputComponent);

	// Bind action events.
	InputComponent->BindAction("Jump", IE_Pressed, this, &AAwesomePlayerController::Jump);
	InputComponent->BindAction("Fire", IE_Pressed, this, &AAwesomePlayerController::Fire);

	// Bind axis events.
	InputComponent->BindAxis("MoveForward", this, &AAwesomePlayerController::MoveForward);
	InputComponent->BindAxis("MoveRight", this, &AAwesomePlayerController::MoveRight);
}

void AAwesomePlayerController::MoveForward(float Val)
{
	if (CachedCharacterMovementComponent)
	{
		// Find out which way the controller is facing and move in that direction.
		const FRotator Rotation = GetControlRotation();
		const FVector Direction = FRotationMatrix(Rotation).GetScaledAxis(EAxis::X);
		CachedCharacterMovementComponent->AddInputVector(Direction * Val);
	}
}

void AAwesomePlayerController::MoveRight(float Val)
{
	if (CachedCharacterMovementComponent)
	{
		// Find out which way the controller is facing and move in that direction.
		const FRotator Rotation = GetControlRotation();
		const FVector Direction = FRotationMatrix(Rotation).GetScaledAxis(EAxis::Y);
		CachedCharacterMovementComponent->AddInputVector(Direction * Val);
	}
}

void AAwesomePlayerController::Jump()
{
	if (CachedCharacterMovementComponent && CachedCharacterMovementComponent->CanEverJump())
	{
		CachedCharacterMovementComponent->Jump();
	}
}

void AAwesomePlayerController::Fire()
{
	// Add custom firing logic here.
	// For example, spawn a projectile or play a firing animation.
}