CREATE INDEX product_kind IF NOT EXISTS
FOR (p:BiologicalProduct) ON (p.kind);

CREATE INDEX product_status IF NOT EXISTS
FOR (p:BiologicalProduct) ON (p.status);

CREATE INDEX patient_blood IF NOT EXISTS
FOR (a:AnimalPatient) ON (a.species, a.bloodType);

CREATE INDEX org_city IF NOT EXISTS
FOR (o:VeterinaryOrganization) ON (o.city);
