source /Users/lul/Documents/code/juypter/.env

create() {
    cd /Users/lul/tmp_mapt/windows
    chmod 777 /Users/lul/tmp_mapt/windows
    podman run -d --name windows-create --rm \
    -v ${PWD}:/workspace:z \
    -e ARM_TENANT_ID=$ARM_TENANT_ID \
    -e ARM_SUBSCRIPTION_ID=$ARM_SUBSCRIPTION_ID \
    -e ARM_CLIENT_ID=$ARM_CLIENT_ID \
    -e ARM_CLIENT_SECRET="$ARM_CLIENT_SECRET" \
    -e AZURE_STORAGE_ACCOUNT="$AZURE_STORAGE_ACCOUNT" \
    -e AZURE_STORAGE_KEY="$AZURE_STORAGE_KEY" \
    quay.io/redhat-developer/mapt:v0.9.9 azure \
        windows create \
        --project-name 'windows-desktop-test' \
        --backed-url "file:///workspace" \
        --conn-details-output '/workspace' \
        --nested-virt \
        --cpus 8 \
        --windows-version '11' \
        --windows-featurepack '23h2-ent' \
        --tags project=openshift-local,user=lul,org=crc,run=test \
        --spot \
        --spot-excluded-regions southafricawest,australiacentral2
    podman logs -f windows-create
}

destroy() {
    cd /Users/lul/tmp_mapt/windows
    podman run -d --name windows-destroy --rm \
    -v ${PWD}:/workspace:z \
    -e ARM_TENANT_ID=$ARM_TENANT_ID \
    -e ARM_SUBSCRIPTION_ID=$ARM_SUBSCRIPTION_ID \
    -e ARM_CLIENT_ID=$ARM_CLIENT_ID \
    -e ARM_CLIENT_SECRET="$ARM_CLIENT_SECRET" \
    -e AZURE_STORAGE_ACCOUNT="$AZURE_STORAGE_ACCOUNT" \
    -e AZURE_STORAGE_KEY="$AZURE_STORAGE_KEY" \
    quay.io/redhat-developer/mapt:v0.9.9 azure \
    windows destroy \
    --project-name 'windows-desktop-test' \
    --backed-url "file:///workspace"
    podman logs -f windows-destroy
}

if [[ $1 == "create" ]]; then
    create
elif [[ $1 == "destroy" ]]; then
    destroy
else
    echo "Usage: win-mapt.sh [create|destroy]"
fi

