---
tags: [planning, api, draft]
status: draft-blocked
---

# API Proposal — DRAFT

> **DO NOT IMPLEMENT.** Draft for review when [[Open Issues]] #8–#14 are resolved. Function names/signatures will change based on what #13 (raw hooks) reveals.

Proposed GTTS API extensions for PhysicX, mapped to the blockers they resolve.

## Tire curves (resolves #10, #8)

```cpp
// Per-wheel-slot curve access — mirrors R3TyreSlot offsets (see [[Data Flow]])
bool setTireCurve(int wheelSlot, TireCurveType type, const CurvePoint* points, int count);
bool getTireCurve(int wheelSlot, TireCurveType type, CurvePoint* outPoints, int* outCount);

enum TireCurveType {
  SLIP_ANGLE,    // +0x6c
  FORCE_SCALE,   // +0xbc
  DRIVE_FORCE,   // +0xf8
  FRICTION_LIMIT,// +0x1ac
  BRAKE_TORQUE   // +0x224
};
```

Rationale: curves are piecewise-linear float arrays in R3TyreSlot; exposing them = exposing what [[TIRECOMPOUND]] decodes to at runtime.

## Telemetry (resolves #9)

```cpp
struct WheelTelemetry {
  float slipAngle, slipRatio;
  float longitudinalForce, lateralForce;
  float verticalLoad;
  float wheelSpeed, steerAngle;
};
bool getWheelTelemetry(int wheelSlot, WheelTelemetry* out);
bool getCarTelemetry(CarTelemetry* out); // CoG, yaw rate, speed, weight distribution F/R
```

Required for the test-driver feedback loop: log → compare vs target feel → reshape curves.

## Suspension (resolves #11)

```cpp
bool setSuspensionParam(int wheelSlot, SuspParam param, float value);
// Spring rate, bump/rebound damping, ARB — maps to [[SUSPENSION]] offsets 0–11, 28/31
```

## Diff / LSD (resolves #12)

```cpp
bool setDiffParam(DiffParam param, float value);
// Preload, lock %, coast side — maps to [[SUSPENSION]] offsets 126–145 + LSD table
```

## Tick rate / hooks (resolves #14, #13)

```cpp
float getPhysicsTickRate();
bool registerPhysicsHook(PhysicsHookPhase phase, Callback fn); // pre/post tire solve
```

## Open design questions

- Per-curve writes vs whole-struct swap? (Whole-struct swap of R3TyreSlot may be simpler and safer)
- Write timing: which physics phase is safe to patch from GTTS?
- Does the Workshop sandbox allow memory writes at all, or need a GT-Beyond-side API addition?

Related: [[GTTS API]], [[Open Issues]], [[Data Flow]], [[Roadmap]]
