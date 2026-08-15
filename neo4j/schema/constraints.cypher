CREATE CONSTRAINT animal_patient_id IF NOT EXISTS
FOR (a:AnimalPatient) REQUIRE a.petId IS UNIQUE;

CREATE CONSTRAINT org_id IF NOT EXISTS
FOR (o:VeterinaryOrganization) REQUIRE o.clinicId IS UNIQUE;

CREATE CONSTRAINT site_id IF NOT EXISTS
FOR (s:Site) REQUIRE s.siteId IS UNIQUE;

CREATE CONSTRAINT product_id IF NOT EXISTS
FOR (p:BiologicalProduct) REQUIRE p.productId IS UNIQUE;

CREATE CONSTRAINT procedure_id IF NOT EXISTS
FOR (d:DonationProcedure) REQUIRE d.procedureId IS UNIQUE;

CREATE CONSTRAINT request_id IF NOT EXISTS
FOR (r:DonationRequest) REQUIRE r.requestId IS UNIQUE;

CREATE CONSTRAINT event_id IF NOT EXISTS
FOR (e:ProvenanceEvent) REQUIRE e.eventId IS UNIQUE;
