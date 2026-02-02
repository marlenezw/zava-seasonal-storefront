# Deployment Troubleshooting Guide

This guide covers common deployment issues and their solutions for the Zava Seasonal Storefront.

## Table of Contents
- [GitHub Actions Workflow Failures](#github-actions-workflow-failures)
- [Azure Container App Issues](#azure-container-app-issues)
- [Docker Build Issues](#docker-build-issues)

---

## GitHub Actions Workflow Failures

### ContainerAppOperationInProgress Error

**Symptom:**
```
ERROR: (ContainerAppOperationInProgress) Cannot modify a container app 'zava-api' 
because there is an active provisioning operation in progress.
```

**Cause:**
This error occurs when multiple deployment operations attempt to update the same Azure Container App simultaneously, or when a previous deployment is still in progress.

**Solution:**
The workflow now includes automatic retry logic with exponential backoff (as of Feb 2026):

- **Max retries:** 5 attempts
- **Wait times:** 30s → 60s → 120s → 240s → 480s (exponential backoff)
- **Total max wait:** ~15 minutes

The deployment will automatically retry if it encounters this error, allowing any in-progress operations to complete.

**Manual Workaround (if needed):**
If you need to manually retry:
1. Wait 2-3 minutes for any in-progress operations to complete
2. Re-run the workflow from the GitHub Actions UI
3. Check the Azure Portal to verify no operations are running on the Container App

---

## Azure Container App Issues

### Authentication Failures

**Symptom:**
```
ERROR: Failed to connect to MSI. Please make sure MSI is configured correctly.
```

**Solution:**
1. Verify that `AZURE_CREDENTIALS` secret is configured in GitHub repository settings
2. Ensure the service principal has appropriate permissions:
   - `Contributor` role on the resource group
   - `AcrPush` role on the Azure Container Registry

### Image Pull Failures

**Symptom:**
```
ERROR: Failed to pull image from registry
```

**Solution:**
1. Verify ACR credentials are valid
2. Check that the image was successfully pushed in the build step
3. Ensure the Container App has the correct registry credentials configured

---

## Docker Build Issues

### Build Context Too Large

**Symptom:**
Build takes a very long time or fails with context size errors

**Solution:**
1. Ensure `.dockerignore` file excludes unnecessary directories:
   - `node_modules/`
   - `.git/`
   - `__pycache__/`
   - `*.pyc`
2. Check that large files aren't accidentally included in the build context

### Dependency Installation Failures

**Symptom:**
```
ERROR: Could not find a version that satisfies the requirement
```

**Solution:**
1. Verify `requirements.txt` contains valid package versions
2. Check for any recently deprecated or removed packages
3. Try running the build locally to debug: `docker build -t test .`

---

## Getting Help

If you encounter issues not covered in this guide:

1. **Check the logs:** Review the full GitHub Actions workflow logs for detailed error messages
2. **Azure Portal:** Check the Container App logs and provisioning status in the Azure Portal
3. **Local testing:** Try building and running the Docker image locally to isolate issues
4. **Re-run workflow:** Many transient issues resolve themselves on retry

## Related Documentation

- [Azure Container Apps Documentation](https://learn.microsoft.com/en-us/azure/container-apps/)
- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [Docker Best Practices](https://docs.docker.com/develop/dev-best-practices/)
