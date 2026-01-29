# Design Document: Vision Realisation Models

## Overview

This design implements three Django models for the vision realization system within the existing `vison_app` structure. The system provides a comprehensive solution for tracking realizations with associated activities and evidence files through a single API endpoint that processes complex form data.

The implementation follows the existing project patterns with models, serializers, views, and URL configuration organized in a modular structure under `vison_app/modules/vision_realisation/`.

## Architecture

### Module Structure
```
vison_app/modules/vision_real

## Components and Interfaces

### Models

#### VisionRealisation
Primary model representing realization records:
```python
class VisionRealisation(models.Model):
    id = models.BigAutoField(primary_key=True)
    valeur_cible_id = models.SmallIntegerField()
    valeur_realisation = models.FloatField()
    date_insertion = models.DateTimeField(auto_now_add=True)
    user_id = models.IntegerField()

    class Meta:
        db_table = '"vision"."vision_realisation"'
```

#### VisionRealisationActivite
Activity model with foreign key relationship:
```python
class VisionRealisationActivite(models.Model):
    id = models.BigAutoField(primary_key=True)
    realisation_id = models.ForeignKey(VisionRealisation, on_delete=models.CASCADE)
    description = models.TextField()
    date_debut = models.DateField()
    date_fin = models.DateField()

    class Meta:
        db_table = '"vision"."vision_realisation_activite"'
```

#### VisionRealisationPreuve
Evidence model with file path storage:
```python
class VisionRealisationPreuve(models.Model):
    id = models.BigAutoField(primary_key=True)
    realisation_id = models.ForeignKey(VisionRealisation, on_delete=models.CASCADE)
    path = models.CharField(max_length=255)
    description = models.CharField(max_length=255)

    class Meta:
        db_table = '"vision"."vision_realisation_preuve"'
```

### Serializers

Following the project pattern with separate read/write serializers:
- `J_VisionRealisationSerializers` - Read serializer with expandable fields
- `I_VisionRealisationSerializers` - Write serializer for input validation

### ViewSet

Custom ViewSet extending `DynamicExpandMixin` and `FlexFieldsModelViewSet`:
```python
class VisionRealisationAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    def create(self, request, *args, **kwargs):
        # Custom implementation for form data processing
```

## Data Models

### Form Data Structure
The API accepts form data with the following structure:
```json
{
  "valeur_cible_id": 15,
  "valeur_realisation": 85.5,
  "user_id": 123,
  "activities": [
    {
      "description": "Formation des employés",
      "date_debut": "2025-01-10",
      "date_fin": "2025-01-15"
    }
  ],
  "preuves": [
    {
      "description": "Rapport de formation",
      "file_index": 0
    },
    {
      "description": "Note sans fichier",
      "file_index": null
    }
  ],
  "preuve_file_0": "<File: rapport_formation.pdf>"
}
```

### File Handling
- Files are uploaded as `preuve_file_N` fields where N matches `file_index`
- Files are saved to a designated media directory
- File paths are stored in the `VisionRealisationPreuve.path` field
- Null `file_index` creates evidence records without files

## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system-essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

### Property Reflection

After analyzing the acceptance criteria, several properties can be consolidated:
- Properties 2.5 and 3.5 both test cascade deletion behavior and can be combined into one comprehensive property
- Properties 4.1 and 4.2 both test nested record creation and can be combined
- Properties 5.1, 5.2, and 5.3 all test successful response format and can be combined

### Core Properties

Property 1: Automatic timestamp assignment
*For any* VisionRealisation instance created through the API, the date_insertion field should be automatically set to a valid timestamp representing the creation time
**Validates: Requirements 1.4**

Property 2: Cascade deletion behavior
*For any* VisionRealisation instance with associated activities and evidence records, deleting the realization should automatically delete all related VisionRealisationActivite and VisionRealisationPreuve records
**Validates: Requirements 2.5, 3.5**

Property 3: Nested record creation
*For any* form data containing activities and preuves arrays, the API should create the correct number of VisionRealisationActivite and VisionRealisationPreuve records linked to the parent realization
**Validates: Requirements 4.1, 4.2**

Property 4: File handling with null index
*For any* preuve in the form data with file_index set to null, the system should create a VisionRealisationPreuve record without a file path
**Validates: Requirements 4.4**

Property 5: File upload and linking
*For any* form data containing preuve_file_N fields, the system should save the files and correctly link them to preuves with matching file_index values
**Validates: Requirements 4.3**

Property 6: Transaction atomicity
*For any* form data that causes a creation failure at any step, no partial data should be saved to the database (all-or-nothing behavior)
**Validates: Requirements 4.5**

Property 7: Successful response format
*For any* successful realization creation, the API should return HTTP 201 status with a response containing the realization ID, all realization fields, and date_insertion in ISO 8601 format with timezone
**Validates: Requirements 5.1, 5.2, 5.3, 5.5**

Property 8: Error response handling
*For any* invalid form data or creation failure, the API should return appropriate error messages without creating partial records
**Validates: Requirements 5.4**

<function_calls>
<invoke name="prework">
<parameter name="featureName">vision-realisation-models

## Error Handling

### Validation Errors
- Invalid field values (negative IDs, invalid dates)
- Missing required fields (valeur_cible_id, user_id)
- Malformed JSON in activities or preuves arrays

### File Upload Errors
- File size limits exceeded
- Invalid file types
- File system permissions issues
- Missing files referenced by file_index

### Database Errors
- Foreign key constraint violations
- Transaction rollback scenarios
- Connection timeouts

### Error Response Format
```json
{
  "error": "Validation failed",
  "details": {
    "field_name": ["Error message"]
  }
}
```

## Testing Strategy

### Dual Testing Approach
The implementation requires both unit tests and property-based tests:

**Unit Tests**:
- Test specific examples of form data processing
- Test edge cases like empty arrays, null values
- Test error conditions and validation failures
- Test file upload scenarios with actual files

**Property-Based Tests**:
- Test universal properties across randomly generated inputs
- Use Django's TestCase with database transactions
- Generate random form data with varying structures
- Verify correctness properties hold for all valid inputs

### Property-Based Testing Configuration
- Use `hypothesis` library for Python property-based testing
- Configure minimum 100 iterations per property test
- Each property test references its design document property
- Tag format: **Feature: vision-realisation-models, Property {number}: {property_text}**

### Test Data Generation
- Generate random realization data with valid field ranges
- Create random activity arrays with valid date ranges
- Generate random preuve arrays with mixed file_index values
- Create temporary test files for upload scenarios

### Database Testing
- Use Django's TransactionTestCase for transaction testing
- Test cascade deletion with actual database operations
- Verify foreign key relationships work correctly
- Test atomic transaction behavior with intentional failures
