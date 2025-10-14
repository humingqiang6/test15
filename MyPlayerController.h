// MyPlayerController.h
#pragma once

#include "CoreMinimal.h"
#include "GameFramework/PlayerController.h"
#include "MyPlayerController.generated.h"

/**
 * A custom PlayerController class to handle player input.
 * This class demonstrates how to bind input actions and axes in Unreal Engine.
 */
UCLASS()
class AMyPlayerController : public APlayerController
{
	GENERATED_BODY()

public:
	AMyPlayerController();

protected:
	// Called when the game starts or when spawned
	virtual void BeginPlay() override;

	// Sets default values for this component's properties
	virtual void SetupInputComponent() override;

public:
	// Called every frame
	virtual void Tick(float DeltaTime) override;

	// Function to handle the "Jump" input action
	void Jump();

	// Function to handle the "MoveForward" input axis
	void MoveForward(float Value);

	// Function to handle the "MoveRight" input axis
	void MoveRight(float Value);
};