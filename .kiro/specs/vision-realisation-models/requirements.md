# Requirements Document

## Introduction

This feature implements three Django models for the vision realization system: VisionRealisation, VisionRealisationActivite, and VisionRealisationPreuve. The system allows users to create realizations with associated activities and evidence files through a single API endpoint that handles complex form data.

## Glossary

- **VisionRealisation**: Main model representing a realization record with target value and actual value
- **VisionRealisationActivite**: Activity model linked to a realization, containing description and date range
- **VisionRealisationPreuve**: Evidence model linked to a realization, containing file path and description
- **FormData**: HTTP form data format that can contain both JSON fields and file uploads
- **API_Endpoint**: REST API endpoint for creating realizations with nested data

## Requirements

### Requirement 1: Vision Realisation Model

**User Story:** As a system user, I want to store realization records with target values and actual values, so that I can track progress against targets.

#### Acceptance Criteria

1. THE VisionRealisation model SHALL have an auto-incrementing ID field
2. THE VisionRealisation model SHALL have a valeur_cible_id field referencing target values
3. THE VisionRealisation model SHALL have a valeur_realisation field storing actual achievement values
4. THE VisionRealisation model SHALL have a date_insertion field automatically set on creation
5. THE VisionRealisation model SHALL have a user_id field referencing the creating user

### Requirement 2: Vision Realisation Activite Model

**User Story:** As a system user, I want to associate activities with realizations, so that I can document what actions were taken to achieve results.

#### Acceptance Criteria

1. THE VisionRealisationActivite model SHALL have an auto-incrementing ID field
2. THE VisionRealisationActivite model SHALL have a realisation_id field linking to VisionRealisation
3. THE VisionRealisationActivite model SHALL have a description field for activity details
4. THE VisionRealisationActivite model SHALL have date_debut and date_fin fields for activity duration
5. WHEN a VisionRealisation is deleted, THE system SHALL cascade delete associated activities

### Requirement 3: Vision Realisation Preuve Model

**User Story:** As a system user, I want to attach evidence files to realizations, so that I can provide proof of achievements.

#### Acceptance Criteria

1. THE VisionRealisationPreuve model SHALL have an auto-incrementing ID field
2. THE VisionRealisationPreuve model SHALL have a realisation_id field linking to VisionRealisation
3. THE VisionRealisationPreuve model SHALL have a path field storing file locations
4. THE VisionRealisationPreuve model SHALL have a description field for evidence details
5. WHEN a VisionRealisation is deleted, THE system SHALL cascade delete associated evidence records

### Requirement 4: Complex Form Data Processing

**User Story:** As an API client, I want to create realizations with activities and evidence in a single request, so that I can efficiently submit complete realization data.

#### Acceptance Criteria

1. WHEN form data contains activities array, THE system SHALL create VisionRealisationActivite records
2. WHEN form data contains preuves array, THE system SHALL create VisionRealisationPreuve records
3. WHEN form data contains preuve_file_N fields, THE system SHALL save files and link them to preuves
4. WHEN file_index is null in preuves, THE system SHALL create preuve record without file
5. THE system SHALL process all data atomically within a database transaction

### Requirement 5: API Response Format

**User Story:** As an API client, I want to receive confirmation of successful realization creation, so that I can verify the operation completed correctly.

#### Acceptance Criteria

1. WHEN realization is created successfully, THE system SHALL return the realization ID
2. WHEN realization is created successfully, THE system SHALL return all realization fields
3. WHEN realization is created successfully, THE system SHALL return HTTP 201 status
4. WHEN creation fails, THE system SHALL return appropriate error messages
5. THE system SHALL return date_insertion in ISO 8601 format with timezone
