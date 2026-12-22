#!/bin/sh

# SPDX-FileCopyrightText: 2026 SOGNO
#
# SPDX-License-Identifier: Apache-2.0

set -e
set -x

git init .

# Checkout last commit with cgmes_schema directory as submodule
git init submodules/cimgen_old_cgmes_schema
git -C submodules/cimgen_old_cgmes_schema remote add origin https://github.com/sogno-platform/cimgen.git
git -C submodules/cimgen_old_cgmes_schema sparse-checkout set cgmes_schema
git -C submodules/cimgen_old_cgmes_schema fetch --depth 1 --filter=blob:none origin cd1458865e60ace77987facf0a4bd11d79130dd4
git -C submodules/cimgen_old_cgmes_schema checkout FETCH_HEAD

git config -f .gitmodules submodule.submodules/cimgen_old_cgmes_schema.path    submodules/cimgen_old_cgmes_schema
git config -f .gitmodules submodule.submodules/cimgen_old_cgmes_schema.url     https://github.com/sogno-platform/cimgen.git
git config -f .gitmodules submodule.submodules/cimgen_old_cgmes_schema.shallow true
git add .gitmodules                 submodules/cimgen_old_cgmes_schema
git submodule absorbgitdirs         submodules/cimgen_old_cgmes_schema

ln -s submodules/cimgen_old_cgmes_schema/cgmes_schema OLD_CGMES_SCHEMAS

# Checkout CGMES2, CGMES3 and all versions of the NC profiles as submodules (using tags cgmes2.4, cgmes3.0, ncp2.2, ..., ncp-2.5.0)
git clone --depth 1 --filter=blob:none --sparse --branch=cgmes2.4  https://github.com/entsoe/application-profiles-library.git submodules/cgmes2.4
git clone --depth 1 --filter=blob:none --sparse --branch=cgmes3.0  https://github.com/entsoe/application-profiles-library.git submodules/cgmes3.0
git clone --depth 1 --filter=blob:none --sparse --branch=ncp2.2    https://github.com/entsoe/application-profiles-library.git submodules/ncp2.2
git clone --depth 1 --filter=blob:none --sparse --branch=ncp2.3.0  https://github.com/entsoe/application-profiles-library.git submodules/ncp2.3.0
git clone --depth 1 --filter=blob:none --sparse --branch=ncp2.3.1  https://github.com/entsoe/application-profiles-library.git submodules/ncp2.3.1
git clone --depth 1 --filter=blob:none --sparse --branch=ncp2.3.2  https://github.com/entsoe/application-profiles-library.git submodules/ncp2.3.2
git clone --depth 1 --filter=blob:none --sparse --branch=ncp2.4.0  https://github.com/entsoe/application-profiles-library.git submodules/ncp2.4.0
git clone --depth 1 --filter=blob:none --sparse --branch=ncp-2.4.1 https://github.com/entsoe/application-profiles-library.git submodules/ncp-2.4.1
git clone --depth 1 --filter=blob:none --sparse --branch=ncp-2.4.2 https://github.com/entsoe/application-profiles-library.git submodules/ncp-2.4.2
git clone --depth 1 --filter=blob:none --sparse --branch=ncp-2.5.0 https://github.com/entsoe/application-profiles-library.git submodules/ncp-2.5.0

git -C submodules/cgmes2.4  sparse-checkout set CGMES/Original/RDFS
git -C submodules/cgmes3.0  sparse-checkout set CGMES/RDFS
git -C submodules/ncp2.2    sparse-checkout set NCP/Original/RDFS
git -C submodules/ncp2.3.0  sparse-checkout set NCP/Original/RDFS
git -C submodules/ncp2.3.1  sparse-checkout set NCP/PastReleases/Original/RDFS
git -C submodules/ncp2.3.2  sparse-checkout set NCP/PastReleases/Original/RDFS
git -C submodules/ncp2.4.0  sparse-checkout set NCP/RDFS
git -C submodules/ncp-2.4.1 sparse-checkout set NCP/RDFS
git -C submodules/ncp-2.4.2 sparse-checkout set NCP/RDFS
git -C submodules/ncp-2.5.0 sparse-checkout set NCP/RDFS

git submodule add -b cgmes2.4  https://github.com/entsoe/application-profiles-library.git submodules/cgmes2.4
git submodule add -b cgmes3.0  https://github.com/entsoe/application-profiles-library.git submodules/cgmes3.0
git submodule add -b ncp2.2    https://github.com/entsoe/application-profiles-library.git submodules/ncp2.2
git submodule add -b ncp2.3.0  https://github.com/entsoe/application-profiles-library.git submodules/ncp2.3.0
git submodule add -b ncp2.3.1  https://github.com/entsoe/application-profiles-library.git submodules/ncp2.3.1
git submodule add -b ncp2.3.2  https://github.com/entsoe/application-profiles-library.git submodules/ncp2.3.2
git submodule add -b ncp2.4.0  https://github.com/entsoe/application-profiles-library.git submodules/ncp2.4.0
git submodule add -b ncp-2.4.1 https://github.com/entsoe/application-profiles-library.git submodules/ncp-2.4.1
git submodule add -b ncp-2.4.2 https://github.com/entsoe/application-profiles-library.git submodules/ncp-2.4.2
git submodule add -b ncp-2.5.0 https://github.com/entsoe/application-profiles-library.git submodules/ncp-2.5.0

git config -f .gitmodules submodule.submodules/cgmes2.4.shallow  true
git config -f .gitmodules submodule.submodules/cgmes3.0.shallow  true
git config -f .gitmodules submodule.submodules/ncp2.2.shallow    true
git config -f .gitmodules submodule.submodules/ncp2.3.0.shallow  true
git config -f .gitmodules submodule.submodules/ncp2.3.1.shallow  true
git config -f .gitmodules submodule.submodules/ncp2.3.2.shallow  true
git config -f .gitmodules submodule.submodules/ncp2.4.0.shallow  true
git config -f .gitmodules submodule.submodules/ncp-2.4.1.shallow true
git config -f .gitmodules submodule.submodules/ncp-2.4.2.shallow true
git config -f .gitmodules submodule.submodules/ncp-2.5.0.shallow true

ln -s submodules/cgmes2.4/CGMES/Original/RDFS            cgmes2.4
ln -s submodules/cgmes3.0/CGMES/RDFS                     cgmes3.0
ln -s submodules/ncp2.2/NCP/Original/RDFS                ncp2.2.0
ln -s submodules/ncp2.3.0/NCP/Original/RDFS              ncp2.3.0
ln -s submodules/ncp2.3.1/NCP/PastReleases/Original/RDFS ncp2.3.1
ln -s submodules/ncp2.3.2/NCP/PastReleases/Original/RDFS ncp2.3.2
ln -s submodules/ncp2.4.0/NCP/RDFS                       ncp2.4.0
ln -s submodules/ncp-2.4.1/NCP/RDFS                      ncp2.4.1
ln -s submodules/ncp-2.4.2/NCP/RDFS                      ncp2.4.2
ln -s submodules/ncp-2.5.0/NCP/RDFS                      ncp2.5.0

# Commit all submodules, shortcut links and this script
chmod +x *.sh
git add --chmod=+x *.sh
git add .
git commit -m "Add profiles as submodules (with sparse checkout) and shortcut links"

# After cloning set sparse-checkout
set_sparse_checkout()
{
    git submodule update --init
    git -C submodules/cimgen_old_cgmes_schema sparse-checkout set cgmes_schema
    git -C submodules/cgmes2.4                sparse-checkout set CGMES/Original/RDFS
    git -C submodules/cgmes3.0                sparse-checkout set CGMES/RDFS
    git -C submodules/ncp2.2                  sparse-checkout set NCP/Original/RDFS
    git -C submodules/ncp2.3.0                sparse-checkout set NCP/Original/RDFS
    git -C submodules/ncp2.3.1                sparse-checkout set NCP/PastReleases/Original/RDFS
    git -C submodules/ncp2.3.2                sparse-checkout set NCP/PastReleases/Original/RDFS
    git -C submodules/ncp2.4.0                sparse-checkout set NCP/RDFS
    git -C submodules/ncp-2.4.1               sparse-checkout set NCP/RDFS
    git -C submodules/ncp-2.4.2               sparse-checkout set NCP/RDFS
    git -C submodules/ncp-2.5.0               sparse-checkout set NCP/RDFS
}
#set_sparse_checkout
