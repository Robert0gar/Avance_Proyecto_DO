#!/bin/bash
echo "Error detectado. Iniciando rollback..."
docker compose down
docker compose up -d
echo "Versión estable restaurada."
