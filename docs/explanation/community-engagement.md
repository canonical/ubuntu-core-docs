---
myst:
  html_meta:
    description: Engage with the Ubuntu Core community. Learn about contributing to Snapd, kernel snaps, gadget snaps, and documentation.
---

(ref-community-engagement_community-engagement)=
# Community engagement

Ubuntu Core is an open source project hosted by Canonical. We warmly welcome community contributions, suggestions, fixes and constructive feedback.

We're committed to:

* actively encouraging community contributions
* providing support and help to both established and potential contributors
* managing our capacity planning to facilitate community engagement
* creating a welcoming environment to foster community spirit (see [Code of conduct](https://ubuntu.com/community/ethos/code-of-conduct))


## Where to find the project

Ubuntu Core does not have its own code repository.  It is instead built entirely from {ref}`snap packages <ref-snaps-in-ubuntu-core_snaps-in-ubuntu-core>` and managed by the snap daemon, Snapd. As a result, the source code for the project is split across several locations, alongside any other snap packages that may be installed:

- **[Snapd](https://github.com/canonical/snapd)** is the background service that manages and maintains snaps, and provides the `snap` command line tool.
- **[gadget snaps](https://github.com/search?q=org%3Acanonical+gadget&type=repositories)** define and configures system properties specific to one or more devices.
- **[kernel snaps](https://github.com/canonical/sample-kernels)** define the Linux kernel to run on each system.
- **[base snaps](https://snapcraft.io/docs/base-snaps)** provide the run-time environment and a minimal set of libraries.

In addition to the above, our {ref}`Documentation <ref-index_ubuntu-core-documentation>` is hosted and built from [https://github.com/canonical/ubuntu-core-docs](https://github.com/canonical/ubuntu-core-docs). See {ref}`How to contribute <ref-contributing_contribute-to-our-docs>` for further details.

## Contributions

Project contributions can take many forms. We aim to be responsive and help contributors navigate the project to enable them to get involved, regardless of what avenues may be available to specific projects. This includes:

* Monitoring platforms including Launchpad, GitHub, Discourse, or others for issues, comments, and pull requests.
* Monitoring communication channels, including IRC, Matrix, Discourse, mailing lists, etc.
* Timely responses to questions, suggestions, and requests for help (aiming for 1-4 working days)
* Timely reviews and merging (when appropriate) of submitted contributions

These actions and responsibilities have been incorporated into our regular team processes to ensure responsiveness proportionate to the capacity of the team/project in question. In particular, we have a daily rotation schedule for issue tracking, forum responses and merge proposals.

## Responsibilities

Both documentation and engineering teams agree to shoulder responsibilities implied by this  commitment to target the goals and handle contributions.

### Documentation team

* Identifying suitable docs-related issues in the project and suggesting them to community
* Reviewing contributions for language, style, and formatting
* Providing guidance to community members regarding docs contributions

### Engineering team

* Reviewing contributions for technical correctness and roadmap alignment
* Interacting with community members regarding technical aspects of the project

## Get in touch

You can find the Ubuntu Core team on the Snapcraft forum:

- [https://forum.snapcraft.io/c/snapd/5](https://forum.snapcraft.io/c/snapd/5)

For interactive discussions, the team can also be found on Matrix.org:

- https://matrix.to/#/#documentation:ubuntu.com
