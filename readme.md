# GitHub Actions documentation pipeline

```mermaid
flowchart LR
    A[Editor] -->|Commit and push| B[devel branch]
    B -->|Raise pull request<br/>into main| C

    subgraph C[Pull request checks]
        direction TB
        C1[Checkout repository] --> C2[Build Sphinx HTML]
        C2 --> C3[Run Sphinx spell check]
    end

    C -->|Checks pass| D{Reviewer<br/>approval}
    D -->|Approved| E[Merge into main]
    D -->|Changes requested| B
    C -.->|Checks fail| B

    E -->|Push to main<br/>triggers workflow| F

    subgraph F[GitHub Actions workflow]
        direction TB
        subgraph F1[build job]
            direction TB
            F11[Checkout repository] --> F12[Build Sphinx HTML]
            F12 --> F13[Run Sphinx spell check]
            F13 --> F14[Upload HTML artifact]
        end
        subgraph F2[deploy job<br/>PRODUCTION environment]
            direction TB
            F21[Download HTML artifact] --> F22[Authenticate to AWS<br/>using OIDC]
            F22 --> F23[Sync HTML using AWS CLI]
        end
        F1 -->|Only if build succeeds| F2
    end

    F23 -->|aws s3 sync --delete| G[(Amazon S3 bucket<br/>documentation site)]
```

Pull requests into `main` run the build and spell check only; nothing is
deployed. After approval and merge, the push to `main` runs the workflow again
and the `deploy` job uploads to S3. The deploy runs only if the build and spell
check succeed.

AWS OIDC requires a configured IAM role whose trust policy allows
`repo:<ORG>/<REPO>:environment:PRODUCTION`. The `--delete` option removes S3
files absent from the build output.
