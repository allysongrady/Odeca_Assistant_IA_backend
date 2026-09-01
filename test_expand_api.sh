#!/bin/bash
# Quick API Test Examples for Starlink Facture Expand Feature

# Base URL
BASE_URL="http://localhost:8000/api"
FACTURE_ID=38

echo "=== Testing Starlink Facture Expand Functionality ==="
echo ""

# Test 1: Basic request without expansion
echo "Test 1: Basic request (no expansion)"
curl -X GET "$BASE_URL/starlink/starlink_facture/$FACTURE_ID/" \
  -H "Content-Type: application/json" \
  -s | python -m json.tool

echo ""
echo "---"
echo ""

# Test 2: Expand client details
echo "Test 2: Expand client_id details"
curl -X GET "$BASE_URL/starlink/starlink_facture/$FACTURE_ID/?expand=client_id" \
  -H "Content-Type: application/json" \
  -s | python -m json.tool

echo ""
echo "---"
echo ""

# Test 3: Expand status details
echo "Test 3: Expand statut_id details"
curl -X GET "$BASE_URL/starlink/starlink_facture/$FACTURE_ID/?expand=statut_id" \
  -H "Content-Type: application/json" \
  -s | python -m json.tool

echo ""
echo "---"
echo ""

# Test 4: Expand kits with kit details
echo "Test 4: Expand kits with full kit details"
curl -X GET "$BASE_URL/starlink/starlink_facture/$FACTURE_ID/?expand=kits.kit" \
  -H "Content-Type: application/json" \
  -s | python -m json.tool | grep -A 20 '"kits"'

echo ""
echo "---"
echo ""

# Test 5: Expand extensions with material details
echo "Test 5: Expand extensions with full material details"
curl -X GET "$BASE_URL/starlink/starlink_facture/$FACTURE_ID/?expand=extensions.materiel" \
  -H "Content-Type: application/json" \
  -s | python -m json.tool | grep -A 20 '"extensions"'

echo ""
echo "---"
echo ""

# Test 6: Multiple nested expansions
echo "Test 6: Expand multiple nested fields"
curl -X GET "$BASE_URL/starlink/starlink_facture/$FACTURE_ID/?expand=client_id,kits.kit,extensions.materiel,autres_frais.autre_frais,abonnements.abonnement" \
  -H "Content-Type: application/json" \
  -s | python -m json.tool

echo ""
echo "=== Test Complete ==="
