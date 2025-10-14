#include "MyCharacter.h"
#include "Camera/CameraComponent.h"
#include "GameFramework/SpringArmComponent.h"
#include "Engine/Engine.h"

// Sets default values
AMyCharacter::AMyCharacter()
{
 	// Set this character to call Tick() every frame.  You can turn this off to improve performance if you don't need it.
	PrimaryActorTick.bCanEverTick = true;

	// Create the camera boom...
	SpringArm = CreateDefaultSubobject<USpringArmComponent>(TEXT("CameraBoom"));
	SpringArm->SetupAttachment(RootComponent);
	SpringArm->bUsePawnControlRotation = true; // Rotate the arm based on the controller

	// Create the camera...
	Camera = CreateDefaultSubobject<UCameraComponent>(TEXT("Camera"));
	Camera->SetupAttachment(SpringArm, USpringArmComponent::SocketName);
	Camera->bUsePawnControlRotation = false; // We don't want the camera to rotate independently
}

// Called when the game starts or when spawned
void AMyCharacter::BeginPlay()
{
	Super::BeginPlay();
	
}

// Called every frame
void AMyCharacter::Tick(float DeltaTime)
{
	Super::Tick(DeltaTime);

	// Handle movement
	AddMovementInput(GetActorForwardVector() * CurrentMovementInput.Y);
	AddMovementInput(GetActorRightVector() * CurrentMovementInput.X);

	// Handle mouse look (camera)
	if (GetController())
	{
		// AddControllerYawInput(CurrentMouseLook.X);
		// AddControllerPitchInput(-CurrentMouseLook.Y); // Negative for conventional look-up/down
	}
}

// Called to bind functionality to input
void AMyCharacter::SetupPlayerInputComponent(UInputComponent* PlayerInputComponent)
{
	Super::SetupPlayerInputComponent(PlayerInputComponent);

	check(PlayerInputComponent);

	// Bind movement events
	PlayerInputComponent->BindAxis("MoveForward", this, &AMyCharacter::MoveForward);
	PlayerInputComponent->BindAxis("MoveRight", this, &AMyCharacter::MoveRight);

	// Bind mouse look events
	PlayerInputComponent->BindAxis("LookUp", this, &AMyCharacter::LookUp);
	PlayerInputComponent->BindAxis("Turn", this, &AMyCharacter::Turn);
}

void AMyCharacter::MoveForward(float Value)
{
	if (Value != 0.0f)
	{
		CurrentMovementInput.Y = Value;
	}
	else
	{
		CurrentMovementInput.Y = 0.0f;
	}
}

void AMyCharacter::MoveRight(float Value)
{
	if (Value != 0.0f)
	{
		CurrentMovementInput.X = Value;
	}
	else
	{
		CurrentMovementInput.X = 0.0f;
	}
}

void AMyCharacter::LookUp(float Value)
{
	// Example: Use Value to control camera pitch
	CurrentMouseLook.Y = Value;
}

void AMyCharacter::Turn(float Value)
{
	// Example: Use Value to control character/camera yaw
	CurrentMouseLook.X = Value;
}